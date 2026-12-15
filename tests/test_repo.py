"""Reading a JSON file: a file that is not UTF-8 text or not JSON is refused by its name (#19).

A refusal that names no file sends the reader to a traceback; `repo.load_json` names the file,
relative to the root it is given, and for a file that is not JSON its line and column.
"""
from __future__ import annotations

import pytest

from oxygen import repo

NOT_JSON = '{\n  "a": 1,\n  "b": \n}\n'


def test_load_json_names_a_file_that_is_not_json_by_line_and_column(tmp_path):
    path = tmp_path / "x.json"
    path.write_text(NOT_JSON, encoding="utf-8", newline="\n")
    with pytest.raises(repo.SourceError) as refused:
        repo.load_json(path, tmp_path)
    assert str(refused.value) == "x.json:4:1: not JSON: Expecting value"


def test_load_json_names_a_file_that_is_not_utf8(tmp_path):
    path = tmp_path / "x.json"
    path.write_bytes(b"\xff\xfe{}")
    with pytest.raises(repo.SourceError) as refused:
        repo.load_json(path, tmp_path)
    assert str(refused.value) == "x.json is not UTF-8 text"
    assert isinstance(refused.value, ValueError)


def test_load_json_without_a_root_names_the_path_as_given(tmp_path):
    path = tmp_path / "x.json"
    path.write_text(NOT_JSON, encoding="utf-8", newline="\n")
    with pytest.raises(repo.SourceError) as refused:
        repo.load_json(path)
    assert str(refused.value) == f"{path.as_posix()}:4:1: not JSON: Expecting value"


def test_load_json_reads_a_valid_file(tmp_path):
    path = tmp_path / "x.json"
    path.write_text('{"a": [1, 2]}', encoding="utf-8", newline="\n")
    assert repo.load_json(path, tmp_path) == {"a": [1, 2]}
