"""A subset of JSON Schema draft-07, validated with the standard library only.

Why Oxygen has its own: every product's bootstrap must check its declaration with no package
installed (blueprint 5.3), and Oxygen's own guards use the same code, so one validator answers
everywhere. CI holds its verdicts equal to jsonschema's (tests/test_jsonsubset.py).

The subset is closed: `check_schema` refuses any keyword this module does not implement, so a
schema can never lean on a rule that would be skipped in silence. Semantics follow draft-07
(https://json-schema.org/draft-07/json-schema-validation): `pattern` searches (it is not
anchored), lengths count characters, an integer may be written 2.0, `true` is never `1`, and a
`$ref` takes no siblings.
"""
from __future__ import annotations

import re

ANNOTATIONS = {"$schema", "$id", "$comment", "title", "description", "default", "examples"}
KEYWORDS = ANNOTATIONS | {
    "type", "enum", "const",
    "properties", "required", "additionalProperties", "patternProperties",
    "minProperties", "maxProperties",
    "items", "minItems", "maxItems", "uniqueItems",
    "minLength", "maxLength", "pattern",
    "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum",
    "anyOf", "allOf", "oneOf", "not",
    "$ref", "definitions",
}
TYPES = ("object", "array", "string", "number", "integer", "boolean", "null")


def is_type(value, name: str) -> bool:
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    if name == "string":
        return isinstance(value, str)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "null":
        return value is None
    if isinstance(value, bool):
        return False
    if name == "number":
        return isinstance(value, (int, float))
    if name == "integer":
        return isinstance(value, int) or (isinstance(value, float) and value.is_integer())
    return False


def json_type(value) -> str:
    for name in ("null", "boolean", "integer", "number", "string", "array", "object"):
        if is_type(value, name):
            return name
    return type(value).__name__


def json_equal(one, two) -> bool:
    """Equality as JSON means it: `true` is not `1`, `1` is `1.0`, order matters in arrays and
    not in objects."""
    if isinstance(one, bool) or isinstance(two, bool):
        return isinstance(one, bool) and isinstance(two, bool) and one == two
    if one is None or two is None:
        return one is None and two is None
    if is_type(one, "number") and is_type(two, "number"):
        return one == two
    if isinstance(one, str) or isinstance(two, str):
        return isinstance(one, str) and isinstance(two, str) and one == two
    if isinstance(one, list) and isinstance(two, list):
        return len(one) == len(two) and all(json_equal(a, b) for a, b in zip(one, two))
    if isinstance(one, dict) and isinstance(two, dict):
        return one.keys() == two.keys() and all(json_equal(one[key], two[key]) for key in one)
    return False


def check_schema(schema, pointer: str = "#") -> list[str]:
    """Every way `schema` leaves the subset; empty when it stays inside."""
    if isinstance(schema, bool):
        return []
    if not isinstance(schema, dict):
        return [f"{pointer}: a schema is an object or a boolean"]
    errors = [f"{pointer}: keyword {key!r} is outside the subset this validator implements"
              for key in schema if key not in KEYWORDS]
    if "$ref" in schema:
        ref = schema["$ref"]
        if not isinstance(ref, str) or not (ref == "#" or ref.startswith("#/definitions/")):
            errors.append(f"{pointer}: $ref {ref!r} must point inside this schema (#/definitions/...)")
        siblings = sorted(set(schema) - {"$ref"} - ANNOTATIONS)
        if siblings:
            errors.append(f"{pointer}: $ref with siblings {siblings}, which draft-07 ignores")
    if "type" in schema:
        named = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        for name in named:
            if name not in TYPES:
                errors.append(f"{pointer}/type: unknown type {name!r}")
    if "items" in schema and not isinstance(schema["items"], (dict, bool)):
        errors.append(f"{pointer}/items: only a single schema is supported, not the array form of 'items'")
    for key in ("pattern",):
        if key in schema:
            errors += _regex(schema[key], f"{pointer}/{key}")
    for key in schema.get("patternProperties", {}):
        errors += _regex(key, f"{pointer}/patternProperties")
    for key in ("properties", "patternProperties", "definitions"):
        for name, sub in schema.get(key, {}).items():
            errors += check_schema(sub, f"{pointer}/{key}/{name}")
    for key in ("additionalProperties", "items", "not"):
        if isinstance(schema.get(key), (dict, bool)):
            errors += check_schema(schema[key], f"{pointer}/{key}")
    for key in ("anyOf", "allOf", "oneOf"):
        if key in schema:
            if not isinstance(schema[key], list) or not schema[key]:
                errors.append(f"{pointer}/{key}: a non-empty array of schemas")
                continue
            for index, sub in enumerate(schema[key]):
                errors += check_schema(sub, f"{pointer}/{key}/{index}")
    return errors


def _regex(pattern, pointer: str) -> list[str]:
    try:
        re.compile(pattern)
    except (re.error, TypeError) as exc:
        return [f"{pointer}: {pattern!r} is not a regular expression ({exc})"]
    return []


def _resolve(root: dict, ref: str):
    if ref == "#":
        return root
    target = root
    for part in ref[2:].split("/"):
        target = target[part.replace("~1", "/").replace("~0", "~")]
    return target


def validate(instance, schema, root=None, pointer: str = "") -> list[str]:
    """Every way `instance` breaks `schema`; empty when it is valid."""
    root = schema if root is None else root
    where = pointer or "(root)"
    if schema is True:
        return []
    if schema is False:
        return [f"{where}: no value is allowed here"]
    if "$ref" in schema:
        return validate(instance, _resolve(root, schema["$ref"]), root, pointer)
    errors: list[str] = []

    if "type" in schema:
        named = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(is_type(instance, name) for name in named):
            errors.append(f"{where}: expected {' or '.join(named)}, found {json_type(instance)}")
    if "enum" in schema and not any(json_equal(instance, option) for option in schema["enum"]):
        errors.append(f"{where}: {instance!r} is not one of {schema['enum']!r}")
    if "const" in schema and not json_equal(instance, schema["const"]):
        errors.append(f"{where}: {instance!r} is not {schema['const']!r}")

    if is_type(instance, "object"):
        properties = schema.get("properties", {})
        patterns = schema.get("patternProperties", {})
        for name in schema.get("required", []):
            if name not in instance:
                errors.append(f"{where}: {name!r} is required")
        for name, value in instance.items():
            matched = False
            if name in properties:
                matched = True
                errors += validate(value, properties[name], root, f"{pointer}/{name}")
            for pattern, sub in patterns.items():
                if re.search(pattern, name):
                    matched = True
                    errors += validate(value, sub, root, f"{pointer}/{name}")
            if not matched and "additionalProperties" in schema:
                errors += validate(value, schema["additionalProperties"], root, f"{pointer}/{name}")
        if "minProperties" in schema and len(instance) < schema["minProperties"]:
            errors.append(f"{where}: fewer than {schema['minProperties']} properties")
        if "maxProperties" in schema and len(instance) > schema["maxProperties"]:
            errors.append(f"{where}: more than {schema['maxProperties']} properties")

    if is_type(instance, "array"):
        if "items" in schema:
            for index, item in enumerate(instance):
                errors += validate(item, schema["items"], root, f"{pointer}/{index}")
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{where}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{where}: more than {schema['maxItems']} items")
        if schema.get("uniqueItems"):
            for first in range(len(instance)):
                if any(json_equal(instance[first], instance[second])
                       for second in range(first + 1, len(instance))):
                    errors.append(f"{where}: items are not unique ({instance[first]!r} repeats)")
                    break

    if is_type(instance, "string"):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{where}: shorter than {schema['minLength']} characters")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{where}: longer than {schema['maxLength']} characters")
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            errors.append(f"{where}: {instance!r} does not match {schema['pattern']!r}")

    if is_type(instance, "number"):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{where}: {instance} is below {schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{where}: {instance} is above {schema['maximum']}")
        if "exclusiveMinimum" in schema and instance <= schema["exclusiveMinimum"]:
            errors.append(f"{where}: {instance} is not above {schema['exclusiveMinimum']}")
        if "exclusiveMaximum" in schema and instance >= schema["exclusiveMaximum"]:
            errors.append(f"{where}: {instance} is not below {schema['exclusiveMaximum']}")

    if "allOf" in schema:
        for sub in schema["allOf"]:
            errors += validate(instance, sub, root, pointer)
    if "anyOf" in schema and all(validate(instance, sub, root, pointer) for sub in schema["anyOf"]):
        errors.append(f"{where}: matches none of anyOf")
    if "oneOf" in schema:
        passing = sum(1 for sub in schema["oneOf"] if not validate(instance, sub, root, pointer))
        if passing != 1:
            errors.append(f"{where}: matches {passing} of oneOf, not exactly one")
    if "not" in schema and not validate(instance, schema["not"], root, pointer):
        errors.append(f"{where}: matches a schema it must not match")
    return errors
