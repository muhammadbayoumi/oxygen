# Oxygen: design-token standards and tools, verified facts

Status: complete
Date: 2026-11-30

## Summary

- **Standard.** The DTCG format's current stable version is **2025.10** (28 Oct 2025): three modules, Format, Color and Resolver, each a "Final Community Group Report". It is "not a W3C Standard nor ... on the W3C Standards Track" and "considered stable". No newer stable version exists; the living draft (8 Sep 2026) says "Do not attempt to implement".
- **Token types.** 13 types: color, dimension, fontFamily, fontWeight, duration, cubicBezier, number, and the composites strokeStyle, border, transition, shadow, gradient, typography.
- **References.** Curly-brace aliases and JSON Pointer `$ref`; groups can use `$extends`.
- **Colour.** 14 colour spaces including `oklch`, with a `hex` fallback.
- **Themes and modes.** Not in the Format module. They live in the **Resolver Module** (`.resolver.json` with `sets`, `modifiers` / `contexts`, `resolutionOrder`, `version` "2025.10"). A modifier cannot reference another modifier, and the number of resolutions is the product of all contexts.
- **No formulas.** DTCG has no expressions, so Supabase's derived colours must be computed by a build step.
- **Tools.**
  - **Style Dictionary** 5.8.0 (Apache-2.0, Node.js 22 or later): 44 built-in formats including Android XML, Compose, Swift and Flutter. 2025.10 support is partial and the resolver is not in core (issue #1590).
  - **Terrazzo** 2.11.0 (MIT): implements the resolver, CSS output per permutation, experimental Swift and Compose plugins.
  - **Tokens Studio**: MIT plugin source and `sd-transforms`, with math and `permutateThemes`; its theme management is a paid feature.
  - **Penpot** (MPL-2.0) and **Figma** read and write DTCG.
  - **No tool or package outputs C# (WinForms) or .NET MAUI XAML**; Oxygen must write that output whichever tool it picks.
- **Supabase at the pin.** A theme overrides 6 to 12 numeric inputs (light 12, dark 9, classic-dark 6). `semantic.css:144-266` derives 34 OKLCH colour roles from them. Stepped brand, warning, destructive, secondary and code scales are per-theme HSL literals.
- **Recommendation (section 4):**
  - DTCG 2025.10 plus a resolver with modifiers `system` x `mode` as Oxygen's source;
  - an Oxygen derive step that bakes the 34 roles per resolution, tested against the design reference's computed hexes;
  - Terrazzo as the first generator, with Oxygen plugins for C# and literal CSS;
  - Style Dictionary as the fallback once its resolver ships.

Scope: (1) W3C Design Tokens Community Group (DTCG) format: version, status, token types, themes and modes; (2) tools that read DTCG and generate platform files (Style Dictionary, Terrazzo, Tokens Studio open-source pieces, others): licence, maintenance, multi-theme generation, C# / CSS / mobile outputs; (3) how Supabase structures themes at supabase/supabase@86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94.

Citation rules used here: repository files as Repo/path:line; anything outside the repositories by its official URL with the supporting snippet quoted; a claim that could not be sourced is marked "unverified (general knowledge)".

## 1. W3C Design Tokens Community Group format

All quotes below were read on 2026-11-30. Spec text was downloaded with curl and searched as plain text, so the quotes are exact (whitespace collapsed).

### 1.1 Current published version and status

| Fact | Source and supporting snippet |
|---|---|
| Current stable version is **2025.10**, published 28 October 2025, made of three modules: Format, Color, Resolver. | https://www.designtokens.org/tr/2025.10/ (index lists `./format/`, `./color/`, `./resolver/`); https://www.designtokens.org/ : "First stable version 2025.10 now available" |
| Announced as the first stable version, with theming as a headline capability. | https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/ (opened): "the specification provides a production-ready, vendor-neutral format for sharing design decisions across tools and platforms"; "What’s new in 2025.10 ... Theming and multi-brand support – manage light/dark modes, accessibility variants, and brand themes without file duplication Modern color specification – full support for Display P3, Oklch, and all CSS Color Module 4 spaces". The 2026 blog page repeats "In October 2025, we announced the first stable version of the Design Tokens specification." (https://www.w3.org/community/design-tokens/2026, post "Thank you, Jina and Val", 17 June 2026) |
| Repository version table: 2025.10, dated 2025-10-28, status Stable; earlier editor's drafts 2021-09-23, 2022-06-14, 2025-07-21 are Draft; `preview` (TR/drafts) is Experimental. | https://github.com/design-tokens/community-group (README table row, quoted with its pipes escaped): "\| 2025.10 \| www.designtokens.org/TR/2025.10/ \| 2025-10-28 \| Stable \|"; "tools can use the date as a version number to signify compliance" |
| Status label: "Final Community Group Report". Not a W3C Standard. Considered stable. | https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/ : "It is not a W3C Standard nor is it on the W3C Standards Track." ... "This specification is considered stable. Further updates will be provided in superseding specifications." |
| The same status section also says "This document was published by the DTCG as a Candidate Recommendation", explained as "While not a W3C recommendation, this classification is intended to clarify that, after extensive consensus-building, this specification is intended for implementation." So "Candidate Recommendation" here is the group's own word, not the W3C Recommendation track. | same URL (Format), and https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/ (identical wording) |
| Licensing of the spec: W3C Community Final Specification Agreement (FSA). | Format report status section: "Please note that under the W3C Community Final Specification Agreement (FSA) other conditions apply."; FAQ: the spec "can be freely implemented by design tools, token transformation libraries, and design systems without licensing barriers." (https://www.designtokens.org/faq/) |
| No newer stable version exists as of 2026-11-30. The living draft index is a "Draft Community Group Report" dated 08 September 2026 that says "This is a preview ... Do not attempt to implement this version of the specification." It still lists only Format, Color, Resolver. | https://www.designtokens.org/TR/drafts/ and https://www.designtokens.org/tr/drafts/resolver/ (both read 2026-11-30) |
| Production guidance from the group: "Start using the specification for production today, especially for new projects." and "The spec is in active development with ongoing refinements." | https://www.designtokens.org/faq/ |
| Editors of the Format module: Louis Chenais, Kathleen McMahon, Drew Powers, Matthew Ström-Awn, Donna Vitan. | Format report header (URL above) |
| Adopters listed on the home page include Figma, Penpot, Sketch, Framer, Adobe, Style Dictionary, Terrazzo, Tokens Studio, Supernova, Knapsack, zeroheight, TokensBrücke, Zeplin and others. A listing is not proof of full conformance. | https://www.designtokens.org/ |

### 1.2 File basics

- Abstract: "This document describes the technical specification for a file format to exchange design tokens between different tools." (Format report, URL above)
- A token is a JSON object with `$value`, optional `$type`, `$description`, `$deprecated`, `$extensions`; groups can carry `$type` and `$deprecated`. `$extensions` is "an object where tools may add proprietary, user-, team- or vendor-specific data" (Format sections 5.2.3, 6.3.2). `$deprecated` "may be used to mark a token as deprecated" (5.2.4, 6.3.1).
- Group extension (new in 2025.10): "6.4 Extending Groups: Groups MAY include an optional $extends property to inherit tokens and properties from another group. $extends MUST NOT reference a token. The $extends property is syntactic sugar for JSON Schema's $ref keyword" (https://www.designtokens.org/tr/2025.10/format/ section 6.4).

### 1.3 Token types defined

Simple types (Format section 8):

| Type (`$type`) | Value shape (quoted) | Section |
|---|---|---|
| `color` | defined in the Color module: object with `colorSpace` (required), `components` (required), `alpha` (optional, "If omitted ... MUST be assumed to be 1"), `hex` (optional fallback, "MUST be formatted in 6 digit CSS hex color notation format") | Format 8.1; Color 4.1 (https://www.designtokens.org/tr/2025.10/color/) |
| `dimension` | "The value MUST be an object containing a numeric value (integer or floating-point) and unit of measurement ("px" or "rem")." | 8.2 |
| `fontFamily` | "a font name or an array of font names (ordered from most to least preferred)" | 8.3 |
| `fontWeight` | "a number value in the range [1, 1000] or one of the pre-defined string values" | 8.4 |
| `duration` | "an object containing a numeric value ... and a unit of milliseconds ("ms") or seconds ("s")" | 8.5 |
| `cubicBezier` | "The value MUST be an array containing four numbers ... [P1x, P1y, P2x, P2y]" | 8.6 |
| `number` | "The value MUST be a JSON number value." (examples: gradient stop positions, unitless line heights) | 8.7 |
| (not yet typed) | 8.8 is non-normative: "Types still to be documented here are likely to include: Font style ... Percentage/ratio ... " and file | 8.8 |

Composite types (Format section 9): `strokeStyle` (9.3), `border` (9.4), `transition` (9.5: duration, delay, timingFunction), `shadow` (9.6: "a single shadow object ... or an array of shadow objects and/or references to shadow tokens"), `gradient` (9.7: stops of `color` and `position`, position clamped to [0, 1]), `typography` (9.8: `fontFamily`, `fontSize`, `fontWeight`, `letterSpacing`, `lineHeight`; lineHeight is "interpreted as a multiplier of the fontSize").

Colour spaces (Color module 4.2): `srgb`, `srgb-linear`, `hsl`, `hwb`, `lab`, `lch`, `oklab`, `oklch`, `display-p3`, `a98-rgb`, `prophoto-rgb`, `rec2020`, `xyz-d65`, `xyz-d50`; components may be the keyword `none` ("The none keyword MAY be used in the components array to indicate that a component is not applicable or not specified", 4.1.1.1). So Supabase's OKLCH literals are expressible natively, with a `hex` fallback for platforms that only take sRGB.

### 1.4 Aliases / references

- "This spec considers the terms "alias" and "reference" to be synonyms" (Format section 7).
- Curly braces: "7.1.1 Curly Brace Syntax (Token References) The curly brace syntax is specifically designed for referencing complete token values and always resolves to the $value property of the target token." Example: `"$value": "{colors.blue}"`.
- JSON Pointer: "7.1.2 JSON Pointer Syntax (Required Support) ... tokens MUST support JSON Pointer notation as defined by [rfc6901], using the $ref property. Tools implementing this specification MUST support JSON Pointer syntax." (`"$ref": "#/colors/blue/$value"` is equivalent to `"{colors.blue}"`.) This lets a token point into part of a composite value, which curly braces cannot.

### 1.5 No formulas, no modes in the Format module

- A plain-text search of the full Format module for "mode", "theme", "operation", "expression" returned zero matches in the spec text (the only "math" and "calc" hits are in the page's own script and stylesheet). So **the Format module defines neither modes/themes nor computed values**.
- The Color module "does not define relative color syntax or color functions"; its section 6 Interpolation is non-normative ("In many cases, colors may be interpolated, or blended, to create new colors.") (https://www.designtokens.org/tr/2025.10/color/).
- Computed values have been requested for years and were left out of 2025.10 (all three messages opened 2026-11-30 in the group's public GitHub-log archive):
  - "Computed Token Values (#81)", James Nash, 2021-12-13: "Computed values is something that's been asked for a number of times, so I'd certainly agree that it deserves consideration. I would also agree that it's too much for the initial, MVP spec." (https://lists.w3.org/Archives/Public/public-design-tokens-log/2021Dec/0012.html)
  - "Token Operations (#224)", Donnie D'Amato, 2023-07-20, proposes an `$operations` key; motivation: "define a small set of tokens to inform the greater set", citing Microsoft Fluent UI's theme designer (https://lists.w3.org/Archives/Public/public-design-tokens-log/2023Jul/0024.html). This is exactly Supabase's model (section 3).
  - "[Meta] Do functions/transforms happen before tokens.json (i.e. to generate it)? Or within tokens.json? (#238)", Drew Powers, 2024-04-30: is the spec "**Static token values** (that have been generated from some previous GUI/design tool)? 2. Or is it **A set of formulae** that must be computed to get the final token values?" (https://lists.w3.org/Archives/Public/public-design-tokens-log/2024Apr/0007.html)
  - The published 2025.10 text answers in practice with static values: no operation, function or expression syntax exists in it (search above).
- Consequence for Oxygen: Supabase's 34 OKLCH formulas (section 3.3) cannot live in DTCG as formulas. Either the build computes them per theme and stores literals, or the formulas stay in a tool-specific `$extensions` entry plus a generator Oxygen owns (see section 4).

### 1.6 Themes and modes: the Resolver Module 2025.10

| Fact | Snippet (https://www.designtokens.org/tr/2025.10/resolver/ unless noted) |
|---|---|
| Purpose | Abstract: "This specification extends the format and describes a method to work with design tokens in multiple contexts (such as “light mode” and “dark mode” color themes)." |
| Status | Same as Format: "Final Community Group Report 28 October 2025"; "It is not a W3C Standard nor is it on the W3C Standards Track."; "This specification is considered stable." (https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/) |
| File | "Users SHOULD use the .resolver.json file extension to name resolver documents." (3.2); JSON, tools "MAY support extensions such as JSONC or JSON5" (3.1) |
| Official JSON Schemas | https://www.designtokens.org/schemas/2025.10/resolver.json (HTTP 200, JSON Schema draft-07, title "DTCG Resolver Schema", `"required": ["version", "resolutionOrder"]`, `version` is `"const": "2025.10"`) and https://www.designtokens.org/schemas/2025.10/format.json (title "DTCG Format Schema"; its `$type` constants are exactly the 13 types of section 1.3). Both downloaded 2026-11-30. These make validation testable in CI. |
| Root properties | `name`, `version` (required), `description`, `sets`, `modifiers`, `resolutionOrder`, `$schema` (4.1 table); `$extensions` "MAY be added to any set, modifier, or inline set/modifier" (4.3) |
| Sets | "A set is a collection of design tokens in DTCG format." (4.1.4); a set holds a `sources` array of inline tokens and/or reference objects such as `{ "$ref": "theme/dark.json" }` (4.2) |
| Modifiers | "A modifier is similar to a set, but allows for conditional inclusion via the contexts map." (4.1.5); "A modifier MUST declare a contexts map of a string value to an array of token sources." (4.1.5.1); "A modifier MAY declare a default value that MUST match one of the keys in contexts." (4.1.5.3) |
| Example | Example 3, a `theme` modifier with contexts `light`, `lightHighContrast`, `dark`, `darkHighContrast`, each pointing at theme JSON files, `"default": "light"` (4.1.5.1) |
| Order | "The resolutionOrder key is an array of sets and modifiers ordered to produce the final result of tokens." (4.1.6); "in case of conflict, the last occurrence of a token in the array produces the final value" (4.1.5.1); "Inline sets and modifiers MUST NOT be referenced in any way." (4.1.6.1) |
| Limits | "A modifier MAY reference a set inside a context value. However a modifier MUST NOT reference any other modifier, not even another context inside the same modifier." (4.1.5.1); "Sets and modifiers MUST NOT reference another modifier." (4.2.1) |
| Inputs and resolution | "The term "input" refers to any selection of context values passed to the tool." (5); "Tools MUST require all inputs match the provided modifier contexts." (6.1); "Aliases MUST NOT be resolved until this step." (6.3) |
| Permutations | "The number of possible resolutions a document may generate may be predicted with the product of all contexts across all modifiers." Example 5: 2 modifiers x 2 contexts = 4 (4.1.5.4) |
| Version string, a defect to know | designtokens.org copy: "4.1.2 Version The document MUST provide a version at the root level, and it MUST be 2025.10." The W3C archive copy of the same report says in its table "version YYYY-MM-DD Y Version. Must be 2025-10-01." and in 4.1.2 "it MUST be 2025-11-01." The two copies disagree. The official schema settles it: `"const": "2025.10"` (row above), and Terrazzo's guide agrees ("version has only one possible value: 2025.10"). Use `"version": "2025.10"`. |
| Open modelling question | Issue #381 "How to model a true 2-dimensional modifier (brand × theme)", opened 2026-01-14: "combining a **theme modifier** (light / dark) with a **brand modifier** (red / blue) so that a single semantic token ... resolves to one of four values. Because modifiers are not allowed to reference other modifiers, I’ve implemented this by having the **theme modifier define the full light/dark structure**, including brand-specific slots ... and then using the **brand modifier to select the appropriate branch**" and asks whether that is the intended pattern (https://lists.w3.org/Archives/Public/public-design-tokens-log/2026Jan/0027.html, opened). This is the same shape as Oxygen's "design system x light/dark". |
| Predecessor | Tokens Studio's resolver-spec repository, "A living document for the resolver proposal for tokens" (GitHub API description), archived, last push 2025-07-23 (https://github.com/tokens-studio/resolver-spec). That it fed the DTCG module is a search-result statement, not checked line by line. |

Mapping to the owner's requirement ("switch the appearance to a different system"): a resolver document with two modifiers, for example `system` (supabase, other-system) and `mode` (light, dark), describes every combination in one file; 2 x 2 = 4 resolutions. Because a modifier cannot reference another modifier, a pairing such as "system X only has a dark mode" must be expressed by the sets each context includes, not by nesting.

## 2. Tools that read DTCG and generate platform files

### 2.0 Registry and repository facts (read 2026-11-30)

Package metadata from the npm registry (`https://registry.npmjs.org/<package>`, fields `dist-tags.latest`, `time`, `license`, `repository`, `deprecated`); repository state from the GitHub REST API (`https://api.github.com/repos/<owner>/<repo>`, fields `archived`, `pushed_at`, `license.spdx_id`); licence text from each repository's LICENSE file on raw.githubusercontent.com.

| Tool | Latest version (date) | Licence (sourced) | Repository state |
|---|---|---|---|
| Style Dictionary (`style-dictionary`) | 5.8.0 (2026-11-03) | Apache-2.0: npm `license` field and https://raw.githubusercontent.com/style-dictionary/style-dictionary/main/LICENSE ("Apache License Version 2.0, January 2004") | github.com/style-dictionary/style-dictionary (moved from amzn/style-dictionary), not archived, last push 2026-11-03, 4,904 stars |
| Terrazzo (`@terrazzo/cli`, `@terrazzo/parser`) | 2.11.0 (2026-11-27) | MIT: npm `license` field and https://raw.githubusercontent.com/terrazzoapp/terrazzo/main/LICENSE ("MIT License Copyright (c) 2021 Drew Powers") | github.com/terrazzoapp/terrazzo, not archived, last push 2026-11-29, 499 stars; packages: cli, parser, plugin-android, plugin-css, plugin-css-in-js, plugin-js, plugin-sass, plugin-swift, plugin-tailwind, plugin-token-listing, plugin-vanilla-extract, token-tools, json-schema-tools and others (GitHub contents API of `packages/`) |
| Terrazzo platform plugins | plugin-css / js / sass / tailwind / vanilla-extract 2.11.0 (2026-11-27); plugin-swift 0.3.4 (2026-10-14); plugin-android 0.1.0 (2026-11-27) | MIT (npm `license` field of each) | same monorepo; the 0.x versions mark swift and android as young |
| Cobalt UI (`@cobalt-ui/cli`) | 1.12.0 (2024-11-24) | MIT | npm `deprecated`: "This package is no longer maintained. Please upgrade to @terrazzo/cli." (Terrazzo's predecessor) |
| Tokens Studio sd-transforms (`@tokens-studio/sd-transforms`) | 2.0.3 (2025-12-10) | MIT: npm and https://raw.githubusercontent.com/tokens-studio/sd-transforms/main/LICENSE ("MIT License Copyright (c) 2023 Hyma BV") | github.com/tokens-studio/sd-transforms, not archived, last push 2025-12-10 |
| Tokens Studio for Figma plugin | (Figma plugin, not on npm) | MIT: https://raw.githubusercontent.com/tokens-studio/figma-plugin/main/LICENSE.md ("MIT License Copyright (c) 2023 Jan Six and Contributors") | github.com/tokens-studio/figma-plugin, not archived, last push 2026-11-28, 1,633 stars |
| Tokens Studio types (`@tokens-studio/types`) | 0.5.2 (2025-01-07) | MIT (npm `license`) | github.com/tokens-studio/types |
| Tokens Studio resolver-spec | n/a | GitHub API reports no licence | github.com/tokens-studio/resolver-spec **archived** (last push 2025-07-23): the proposal that became the DTCG Resolver Module |
| Theo (Salesforce, `theo`) | 8.1.5 (2020-01-27) | BSD-3-Clause (npm `license`; GitHub API `spdx_id`) | github.com/salesforce-ux/theo **archived**; not a candidate |
| DTCG spec repository | n/a | GitHub API `NOASSERTION` (custom LICENSE.md); the spec itself is under the W3C Community Final Specification Agreement (section 1.1) | github.com/design-tokens/community-group, last push 2026-11-01 |

### 2.1 Style Dictionary

| Topic | Fact | Source and snippet |
|---|---|---|
| Version, licence | 5.8.0, 2026-11-03; Apache-2.0 | section 2.0 |
| Runtime | Node.js 22 or later since v5.0.0 | v5.0.0 release (2025-05-16), https://github.com/style-dictionary/style-dictionary/releases/tag/v5.0.0 : "BREAKING: minimum NodeJS version required is now v22.0.0" |
| DTCG support | First-class DTCG since v4; 2025.10 only partly | https://styledictionary.com/info/dtcg/ : "As of version 4 , Style Dictionary has first-class support for the DTCG format. Important note: the latest format 2025.10 does not have full support yet in Style Dictionary This is a work in progress in v5" |
| 2025.10 pieces shipped | Reference syntax fixed to DTCG braces (5.0.0); structured colour objects in all 14 colour spaces (5.3.0); dimension objects (5.4.0); duration objects and `$root` naming (5.7.0) | GitHub releases (https://github.com/style-dictionary/style-dictionary/releases): v5.3.0 "Add support for DTCG v2025.10 structured color format in color transformers ... Support for all 14 DTCG color spaces ... When a DTCG color object includes a hex property, it will be used as a fallback when the color is out-of-gamut for sRGB"; v5.4.0 "Add support for DTCG v2025.10 dimension token type object value"; v5.7.0 "Add support for DTCG v2025.10 duration token values" and "Ignore a trailing DTCG v2025.10 $root path segment in the built-in name transforms" |
| Resolver module | **Not in core** as of 5.8.0. Tracking issue #1590 "Support for DTCG v2025.10" (open, last updated 2026-10-12) lists "Resolvers: support the new resolver module" without a tick. No release note from v4.1.3 to v5.8.0 (40 releases scanned for resolver / modifier / `$ref` / JSON Pointer / `$extends`) mentions it. | https://github.com/style-dictionary/style-dictionary/issues/1590 ; maintainer comment 2026-03-20: "resolver will be some work to create a parser and handle the multi-output. Right now, multi-dimensional theming is done in some contexts already (e.g. Tokens Studio) and happens outside the scope of SD ... nothing as far as I know is blocking folks from just taking care of it themselves in an abstraction layer on top of SD in the meantime." Design agreed in comments (2026-08-31, 2026-09-18): "A resolver property as an alternative to source, parsed by SD, producing every permutation from one instance" and a destination "function receiving the inputs". A contributor reports running "DTCG resolver modifiers in production on SD 5.x at Autodesk (Weave Design System)" as such a layer: a parser of "Around 180 lines with validation" plus a loop that "runs one build per combination" (2026-08-27). |
| How it builds several themes today | No theme concept in core: one build per combination, with the `source` globs chosen per theme | Example `multi-brand-multi-platform` README: "it's necessary to use a **custom build script** to process the tokens for each one of the possible brand/platform combinations" and the script "loops on all the possible combinations of "platform" (web, iOS, Android) and "brand"" (https://raw.githubusercontent.com/style-dictionary/style-dictionary/main/examples/advanced/multi-brand-multi-platform/README.md lines 5, 17; build.js lines 8-14, 62-70) |
| Built-in formats (44) | `css/variables`, `scss/*`, `less/*`, `stylus/variables`, `javascript/*`, `typescript/*`, `android/resources`, `android/colors`, `android/dimens`, `android/fontDimens`, `android/integers`, `android/strings`, `compose/object`, `ios/*` (Objective-C), `ios-swift/class.swift`, `ios-swift/enum.swift`, `ios-swift/any.swift`, `css/fonts.css`, `json*`, `sketch/palette*`, `flutter/class.dart` | https://styledictionary.com/reference/hooks/formats/predefined/ (h3 headings counted 2026-11-30) |
| Built-in transform groups | web, js, scss, css, less, html, android, compose, ios, ios-swift, ios-swift-separate, assets, flutter, flutter-separate, react-native | https://styledictionary.com/reference/hooks/transform-groups/predefined/ |
| C# / .NET | **None built in.** The formats page has zero occurrences of C#, csharp, dotnet, .NET, xaml, maui, winforms or ResourceDictionary. A C# (WinForms) or XAML (MAUI) output must be written as a custom format. | same formats page (plain-text count) |
| Extension points | `StyleDictionary.registerFormat({ name, format: ({ dictionary, options }) => ... })`, custom transforms, parsers, preprocessors, actions, file headers; 5.8.0 exposes `stripMetaProps`, `formatJS`, `isColor` "so that custom formats and transforms can reuse the same helpers as the built-in ones" | https://styledictionary.com/reference/hooks/formats/ ; v5.8.0 release notes |
| References in outputs | Built-in formats that keep references (`outputReferences`): css/variables, scss/variables, less/variables, android/resources, compose/object, ios-swift/class.swift, flutter/class.dart | https://styledictionary.com/reference/hooks/formats/ : "The current list of formats that handle outputReferences : css/variables scss/variables less/variables android/resources compose/object ios-swift/class.swift flutter/class.dart" |
| Maintenance | Frequent releases: 29 GitHub releases from 5.0.0 (2025-05-16) to 5.8.0 (2026-11-03); moved to its own GitHub org | section 2.0 and the GitHub releases API (`/repos/style-dictionary/style-dictionary/releases`) |

### 2.2 Terrazzo (formerly Cobalt UI)

| Topic | Fact | Source and snippet |
|---|---|---|
| Version, licence | `@terrazzo/cli` and `@terrazzo/parser` 2.11.0, 2026-11-27; MIT | section 2.0 |
| What it is | "Terrazzo takes DTCG design token JSON and generates code for any platform (e.g. CSS , Sass , JS/TS , and more)." CLI commands: `init`, `build`, `lint`, `check [file]` ("Validate a given tokens JSON meets the DTCG specification"), `bundle [file]` ("Bundle a resolver that references multiple files into a single JSON file") | https://terrazzo.app/docs/ |
| Lineage | "Terrazzo was in version 0.x until the stable release of DTCG ... (1.x is Cobalt, so the version numbering continues)"; "Cobalt 2.0 has been renamed Terrazzo. Same project, same maintainers" | https://terrazzo.app/docs/guides/migrating-v2/ |
| DTCG support | Types documented: Color, Dimension, Font Family, Font Weight, Duration, Cubic Bézier, Number, Stroke Style, Border, Transition, Shadow, Gradient, Typography; "In addition, Terrazzo also allows 3 additional custom types: Link , Boolean , and String" | https://terrazzo.app/docs/guides/dtcg/ |
| Resolver module | **Supported in 2.x.** "A resolver is the new way to describe your whole tokens system, including theming and alternate versions of tokens. Resolvers are a DTCG standard, and the successor to legacy modes that are only understood by Terrazzo/Cobalt." Its example resolver uses `"version" : "2025.10"` and the guide says "version has only one possible value: 2025.10". | https://terrazzo.app/docs/guides/resolvers/ |
| Stale doc line to discount | The getting-started page still says "Terrazzo is the only tool that supports the full DTCG format (support for resolvers and other 2025.10 features coming in 2.0!)" although 2.x has shipped with resolvers. The comparison claim is the project's own and was not independently verified. | https://terrazzo.app/docs/ |
| How it builds several themes | Plugins ask the resolver for the permutations they need: the plugin API exposes `resolver.apply(input)` ("will produce a single tokens set. This must be called once per permutation") and `resolver.listPermutations()` ("Returns an array of all possible inputs"). Plugins should "only calculate what has been explicitly asked for" because many modifiers multiply the work. | https://terrazzo.app/docs/reference/plugin-api/ ; https://terrazzo.app/docs/guides/migrating-v2/ |
| CSS output of themes | "The CSS plugin can map resolver contexts into CSS media queries, classnames, or any CSS selector", via `permutations: [{ input: { mode: "dark" }, prepare: (contents) => ... }]`; all permutations are combined "in declaration order, into one .css file", for example `[data-mode="dark"] { ... }` and `@media (prefers-color-scheme: dark) { :root { ... } }` | https://terrazzo.app/docs/integrations/css/ |
| Official plugins | css, css-in-js, js, sass, tailwind, vanilla-extract, token-listing, swift, android (repository `packages/` listing, section 2.0) | GitHub contents API |
| Swift | "Generate Swift asset catalogs from DTCG tokens." Output: a `Tokens.xcassets` catalog. "This plugin is still experimental" | https://terrazzo.app/docs/integrations/swift/ (plugin-swift 0.3.4) |
| Android | "Generate Jetpack Compose code from DTCG tokens." Output `Tokens.kt` with an interface and `TokensLight` / `TokensDark` objects chosen at runtime (`if (isSystemInDarkTheme()) TokensDark else TokensLight`); "Only color tokens are supported for now."; "This plugin is still experimental" | https://terrazzo.app/docs/integrations/android/ (plugin-android 0.1.0, published 2026-11-27) |
| Flutter, Android XML, .NET (C#, MAUI XAML) | **No official plugin** (none in the `packages/` listing). Must be written with the plugin API. | GitHub contents API; https://terrazzo.app/docs/integrations/custom/ : "See the Plugin API docs for instructions on how to build your own Terrazzo plugin from scratch." |
| Extension model | Two steps, `transform` then `build`: "transform is for generating values, and build is for assembling those values"; transforms are shared so one plugin can read another's (`enforce: "post"`). | https://terrazzo.app/docs/reference/plugin-api/ |
| Maintenance | Releases in lockstep across packages, latest 2026-11-27; last push 2026-11-29; 499 stars (smaller community than Style Dictionary's 4,904) | section 2.0 |

### 2.3 Tokens Studio: the open-source pieces

Tokens Studio is a company with a Figma plugin, a paid platform and several open-source libraries. Only the libraries and the plugin source are open; some plugin features are paid.

| Piece | Licence (sourced) | What it does | Source and snippet |
|---|---|---|---|
| Tokens Studio for Figma (plugin source) | MIT (LICENSE.md, section 2.0) | Authoring tokens in Figma; "Token Format" setting offers "Current Tokens Studio "legacy" format" and "W3C DTCG spec format"; "The default is `legacy format`." The page names no DTCG version and says the DTCG "specifies additional token types and their accepted values, which we will support in future releases." Release 2.13.5 (2026-11-30) still fixes DTCG details ("fix: read DTCG offsetX/offsetY on shadow tokens"). | https://docs.tokens.studio/manage-settings/token-format ; https://github.com/tokens-studio/figma-plugin/releases |
| Paid features of that plugin | (commercial) | "Themes management", "Color modifiers", "Branch management when syncing Tokens to external storage providers", "Visual flow and table views"; "Without a paid subscription, you can still apply tokens and themes in Figma that someone else has created." Multi-dimensional theming is documented under "Themes (pro)". | https://docs.tokens.studio/get-started/pro-licence ; https://docs.tokens.studio/themes/themes-pro (search snippet) |
| `@tokens-studio/sd-transforms` 2.0.3 | MIT | Style Dictionary transforms for Tokens Studio JSON: "Check and evaluate Math expressions (transitive) -> `ts/resolveMath`", "Transform color modifiers from Tokens Studio to color values -> `ts/color/modifiers`", "Transform typography objects to Android Compose shorthand"; `permutateThemes` "allows passing the data from your `$themes.json`, and will give back an object with all the different permutations" (2 groups x 2 themes gives `light_casual`, `dark_casual`, `light_business`, `dark_business`). Peer dependency `style-dictionary ^5.0.0`; math evaluated with the `expr-eval-fork` dependency. 272,728 npm downloads in the week 2026-11-23..29. | https://raw.githubusercontent.com/tokens-studio/sd-transforms/main/README.md (lines 23-45, 324-360, 560-566); package.json; https://api.npmjs.org/downloads/point/last-week/@tokens-studio/sd-transforms |
| Math in token values | (plugin feature) | "Tokens Studio supports math equations to calculate the Value of a Token." ... "Math as a Token value is not mentioned in the most recent Design Tokens Community Group W3C specifications." | https://docs.tokens.studio/manage-tokens/token-values/math |
| TokenScript interpreter (`@tokens-studio/tokenscript-interpreter` 0.38.0, 2026-05-28) | MPL-2.0 (npm `license`; GitHub org listing) | "**Tokenscript** is a dsl that interprets design tokens. With Tokenscript you can write custom functions and ship logic directly with your design tokens." "*This is an early public release. This project is under active development.*" Aimed at "**tool builders**". Not part of DTCG. | https://github.com/tokens-studio/tokenscript-interpreter (README) |
| Graph engine (`@tokens-studio/graph-engine` 4.7.0, 2025-05-26) | MPL-2.0 | "Graph engine for resolvers and generators" (repository description); node-based generation of tokens | https://github.com/tokens-studio/graph-engine |
| resolver-spec | no licence (GitHub API) | archived 2025-07; the proposal behind the DTCG Resolver Module | https://github.com/tokens-studio/resolver-spec |

### 2.4 Other options seen (open source first)

| Option | Licence (sourced) | Role | Source and snippet |
|---|---|---|---|
| Penpot | MPL-2.0 (GitHub API `spdx_id`; LICENSE "Mozilla Public License Version 2.0"); 62,934 stars, pushed 2026-11-30 | Open-source design tool with native tokens: "Penpot Design Tokens adhere to the Design Tokens Format Module"; "Token sets can be enabled or disabled"; "the tokens that are in the set that appears last in the list will override the previous ones"; "Themes are multidimensional, this means that you can have more than one theme active at the same time"; import "a JSON file comprising all tokens, token sets and token themes", a folder "one per Token Set", or a .zip; mentions `$themes.json` and `$metadata.json`. No resolver mention. An authoring source, not a code generator. | https://help.penpot.app/user-guide/design-tokens/ |
| Figma (native variables) | proprietary | "Figma reads and writes design tokens in the Design Tokens Community Group format"; "Right-click a mode and choose Export mode to export variables from Figma as JSON for your build pipeline" ... "Each file lands as its own mode." One file per mode, so Figma modes map onto resolver contexts. The page shows no date and no DTCG version. | https://www.figma.com/resource-library/how-to-use-design-tokens-in-figma/ |
| TokensBrücke (`tokens-bruecke`) | MIT (npm `license`), 3.32.1 2026-11-25 | Figma plugin and CLI: "TokensBruecke exports Figma variables and styles as design tokens JSON compatible with the DTCG 2025.10 specification, and imports tokens back into Figma variables. Use it as a Figma plugin, as a CLI in CI and agent workflows, or as a library in your build." (the project's own claim) | npm registry; https://github.com/tokens-bruecke/figma-plugin README line 10 |
| Theo (Salesforce) | BSD-3-Clause | archived; last release 2020 | section 2.0 |
| Cobalt UI | MIT | deprecated in favour of Terrazzo | section 2.0 |
| Flutter-side DTCG readers on pub.dev | MIT (pub.dev license tags) | `w3c_dtcg_format` 1.0.0 (2026-10-31): "A Dart reader, validator, resolver and writer for the W3C Design Tokens Community Group Format Module, revision 2025.10" (0 likes, 789 downloads in 30 days); `dtcg_theme` 0.7.1: "a ThemeExtension per mode" (0 likes, 318 downloads). Tiny; not a basis for a hub. | https://pub.dev/api/packages/w3c_dtcg_format , https://pub.dev/api/packages/dtcg_theme (+ /score) |
| .NET generators | n/a | **None widely used.** npm searches for style-dictionary + csharp / dotnet / maui / xaml and dtcg + csharp / xaml returned no generator package; NuGet searches ("design tokens", "dtcg", "designtokens") returned only single design systems shipping their own tokens (for example `Ivy.DesignSystem` "Provides design tokens as C# static classes", 85,354 downloads) and a few small DTCG-related packages (`Fuaran.UI.ThemeManifest`, 8,381 downloads). No DTCG-to-WinForms or DTCG-to-MAUI generator with a community. | https://registry.npmjs.org/-/v1/search?text=... ; https://azuresearch-usnc.nuget.org/query?q=... (queried 2026-11-30) |

Commercial platforms (Supernova, zeroheight, Specify, Knapsack) appear on the DTCG adopters list (section 1.1) but are closed-source services; they were not evaluated.

### 2.5 Output coverage matrix (what exists without writing code)

| Target | Style Dictionary 5.8 (built in) | Terrazzo 2.11 (official plugin) | Notes |
|---|---|---|---|
| CSS custom properties | `css/variables` | `plugin-css` (with resolver `permutations` mapped to any selector or media query) | both mature |
| Sass / Less / Stylus | `scss/*`, `less/*`, `stylus/variables` | `plugin-sass` | |
| JS / TS | `javascript/*`, `typescript/*` | `plugin-js`, `plugin-css-in-js`, `plugin-vanilla-extract` | |
| Tailwind | example `tailwind-preset` | `plugin-tailwind` (Tailwind v4 theme) | |
| Android XML resources | `android/resources`, `android/colors`, `android/dimens`, `android/fontDimens`, `android/integers`, `android/strings` | none | |
| Jetpack Compose (Kotlin) | `compose/object` | `plugin-android` 0.1.0, experimental, colours only, generates Light/Dark objects from the resolver | |
| iOS Swift | `ios-swift/class.swift`, `ios-swift/enum.swift`, `ios-swift/any.swift` (+ Objective-C `ios/*`) | `plugin-swift` 0.3.4, experimental, generates an `.xcassets` catalog | |
| Flutter (Dart) | `flutter/class.dart` (transform groups `flutter`, `flutter-separate`) | none | |
| .NET MAUI `ResourceDictionary` (XAML) | none: custom format | none: custom plugin | must be written |
| C# for WinForms (.NET Framework 4.8) | none: custom format | none: custom plugin | must be written |
| Several themes in one run | no: one build per theme (example build loop); resolver support planned (issue #1590) | yes: DTCG resolver, `listPermutations()` | |
| Runtime language | Node.js 22+ | Node.js (CLI; parser also runs in browser or Bun) | Oxygen's consumers (C#, Python) would only need the generated files, not Node |

Weekly npm downloads 2026-11-23..29 (https://api.npmjs.org/downloads/point/last-week/<package>): style-dictionary 2,833,703; @terrazzo/parser 342,812; @terrazzo/cli 308,742; @terrazzo/plugin-css 293,808; @tokens-studio/sd-transforms 272,728; @terrazzo/plugin-android 429; @terrazzo/plugin-swift 116.

## 3. Supabase theme structure at the pin

Supabase files are cited as `supabase/<path>:<line>` at the pin 86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94. They were re-read on 2026-11-30 from the sparse checkout at `C:/Users/Muham/.cache/scrapex/supabase-86c813ec03e3` (`git rev-parse HEAD` printed `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94`). Fact ids (B-0xx) are from `python -I "C:/Users/Muham/Desktop/mbi/out/design-reference-drafts/tools/facts_query.py" --group foundations --facet color` (71 facts, all verified, confirmed or corrected).

### 3.1 The model in one sentence

"Themes override the small set of inputs below; every semantic color is then derived from them in OKLCH. The stepped numeric scales (brand / warning / destructive / secondary) are NOT derived here — they live as per-theme values in the theme files" (`supabase/packages/ui/build/css/source/semantic.css:4-7`; fact B-003).

So a Supabase theme has three layers:

| Layer | What it holds | Where |
|---|---|---|
| Inputs (knobs) | about a dozen numbers: hue, chroma, surface lightness, contrast, text levels, elevation step, status lightness, field alpha | `:root` defaults in `supabase/packages/ui/build/css/source/semantic.css:10-142`; per-theme overrides at the top of each theme file |
| Formulas (semantic roles) | 34 colour roles, each an `oklch(...)` expression of the inputs, many using CSS relative colour syntax (`oklch(from var(--background) calc(l + ...) c h)`) | `supabase/packages/ui/build/css/source/semantic.css:144-266` |
| Literal stepped scales | brand / warning / destructive / secondary / code-block steps as HSL triples, one set per theme | `supabase/packages/ui/build/css/themes/light.css:28-59`, `dark.css:15-43`, `classic-dark.css:11-39` |

A fourth layer maps roles to utilities: `@theme inline { --color-background: var(--background); ... }` (`supabase/packages/config/css/theme.css:9-38`), then backwards-compatible names (`:40-61`) and the stepped scales wrapped as `hsl(var(--brand-200))` (`:62-86`). A legacy alias layer (`compat.css`) maps old names onto the semantic roles; "Nothing new should reference them" (fact B-036, `supabase/packages/ui/build/css/source/compat.css:1-56`).

### 3.2 The inputs per theme (counted from the files)

| Theme file | Selector | Inputs it sets (besides the stepped scales) | Count |
|---|---|---|---|
| `:root` defaults | `:root` | `--hue`, `--surface-hue`, `--primary-hue`, `--chroma`, `--surface`, `--foreground-lightness`, `--muted-foreground-level`, `--tertiary-foreground-level`, `--contrast`, `--brand-hue-reference`, `--status-hue-pull`, `--expressive-chroma`, `--warning-lightness`, `--destructive-lightness`, `--info-lightness`, `--field-alpha`; shared constants `--contrast-text-floor` 0.9, `--contrast-border-floor` 0.05 and elevation ratios `--elevation-1..4` = 1, 1.5, 2, 3; derived helpers such as `--contrast-delta`, `--tone-span`, `--elevation-step` (a theme may override it), `--muted-alpha` | 16 inputs (`supabase/packages/ui/build/css/source/semantic.css:20-31,46,107-108,139-142,218`); constants `:51-52,70-73` |
| `light.css` | `[data-theme='light'], .light` | `--hue` 159, `--surface-hue` 34, `--chroma` 0, `--surface` 0.995, `--elevation-step` 0.024, `--contrast` 0.53, `--foreground-lightness` 0.1, `--muted-foreground-level` 0.65, `--tertiary-foreground-level` 0.5, `--warning-lightness` 0.68, `--destructive-lightness` 0.52, `--info-lightness` 0.54 | 12 (`supabase/packages/ui/build/css/themes/light.css:1-26`) |
| `dark.css` | `[data-theme='dark'], .dark` | `--hue` 159, `--chroma` 0.005, `--surface` 0.19, `--elevation-step` 0.025, `--contrast` 0.5, `--foreground-lightness` 0.95, `--muted-foreground-level` 0.8, `--tertiary-foreground-level` 0.65, `--field-alpha` 0.12 | 9 (`supabase/packages/ui/build/css/themes/dark.css:1-13`) |
| `classic-dark.css` | `[data-theme='classic-dark'], .classic-dark` | `--hue` 159, `--chroma` 0.014, `--surface` 0.205, `--foreground-lightness` 0.97, `--muted-foreground-level` 0.72, `--tertiary-foreground-level` 0.52 | 6 (`supabase/packages/ui/build/css/themes/classic-dark.css:1-9`) |
| `faux-classic-dark.css` | same selector as classic-dark | `--hue` 159, `--chroma` 0.018, `--surface` 0.16, `--foreground-lightness` 0.985, levels 0.72 / 0.52; comment: it "intentionally follows the standard dark theme" | 6 (`supabase/packages/ui/build/css/themes/faux-classic-dark.css:1-13`); not imported anywhere in the checkout (fact B-069) |

Every theme file also sets `--helpers-os-appearance: Light` or `Dark` (`light.css:3`, `dark.css:3`, `classic-dark.css:3`, `faux-classic-dark.css:7`), a label telling which OS appearance the theme belongs to. An input a theme does not set falls back to `:root`; for example classic-dark keeps `:root`'s `--field-alpha` 0.015, which `dark.css:12` calls too faint on dark plates (fact B-M1-002).

### 3.3 The 34 derived roles (`supabase/packages/ui/build/css/source/semantic.css:144-266`)

`--background`(145), `--foreground`(147), `--foreground-contrast`(154), `--card`(156), `--card-foreground`(157), `--popover`(158), `--popover-foreground`(159), `--primary`(167), `--primary-foreground`(168), `--secondary`(172), `--secondary-foreground`(175), `--tertiary`(176), `--tertiary-foreground`(181), `--muted`(185), `--muted-foreground`(190), `--accent`(194), `--accent-foreground`(195), `--field`(219), `--control-raised`(220), `--control`(221), `--warning`(223), `--destructive`(224), `--warning-foreground`(235), `--destructive-foreground`(238), `--info`(241), `--info-foreground`(242), `--border-destructive`(247), `--border-warning`(248), `--border-info`(249), `--border-brand`(250), `--border`(252), `--input`(255), `--border-control-hover`(263), `--ring`(266). The other four declarations in that range are helpers (`--foreground-chroma`, `--tertiary-foreground-mix`, `--muted-foreground-mix`) and one input (`--field-alpha`).

Examples of the formulas:
- `--background: oklch(var(--surface) calc(var(--chroma) * 0.5) var(--surface-hue));` (`semantic.css:145`)
- `--card: oklch(from var(--background) calc(l + var(--elevation-step) * var(--elevation-1)) c h);` (`semantic.css:156`)
- `--primary: oklch(0.76 0.15 var(--primary-hue));` mode-invariant (`semantic.css:161-167`)
- `--warning-hue: clamp(65, calc(75 + (var(--primary-hue) - var(--brand-hue-reference)) * var(--status-hue-pull)), 95);` (`semantic.css:109-113`)
- `--warning-foreground: oklch(from var(--warning) clamp(0.12, calc((0.62 - l) * 100), 0.99) calc(c * 0.08) h);` a hard flip of on-colour ink around L 0.62 (`semantic.css:227-237`)
- `--border: oklch(from var(--foreground) l calc(c * 0.54) h / calc(2% + 20% * var(--contrast-border)));` (`semantic.css:252-254`)

### 3.4 How a theme is selected and ordered

- Load order: `global.css`, `semantic.css`, `compat.css`, `themes/dark.css`, `themes/light.css`; "This order is significant because :root and a single class selector have equal specificity" (`supabase/packages/config/tailwind.config.css:9-17`; fact B-002). `classic-dark.css` is imported by Studio itself (fact B-068).
- The switcher list is data: `{ name: 'System', value: 'system' }, { name: 'Dark', value: 'dark' }, { name: 'Light', value: 'light' }, { name: 'Classic Dark', value: 'classic-dark' }` (`supabase/packages/ui/src/components/ThemeProvider/singleThemes.ts:6-11`). Docs name them Light, Dark (Classic dark), Deep dark, plus System which "will automatically switch between light and dark themes based on the user's system settings" (`supabase/apps/design-system/content/docs/theming.mdx:8-16`; the doc-vs-code name mismatch is fact B-070).
- Any theme whose name contains `dark` turns on the `dark:` variant and the dark Radix palette (fact B-072, `supabase/packages/config/css/variants.css:7-12`).
- Stated reason for CSS properties: "1. It is easy for the team to update the theme without changing 100s of files. 2. We could offer custom or additional themes in future." (`supabase/apps/design-system/content/docs/theming.mdx:26-30`; fact B-071).

### 3.5 Known irregularities a pipeline must carry (not hide)

- `:root` says it mirrors dark but does not (chroma 0.016 vs 0.005, surface 0.17 vs 0.19, field-alpha 0.015 vs 0.12) (fact B-006; `semantic.css:23-25` vs `dark.css:5-13`).
- `--color-brand` is `hsl(var(--brand-default))`, deliberately not `--primary` (`supabase/packages/config/css/theme.css:77`; `semantic.css:161-166`; fact B-044): brand #3fcf8e/#3ecf8e vs primary #45cd8e.
- In light, `--card`, `--popover` and `--secondary` compute to L above 1 and clamp to pure white (facts B-012..B-014, B-037).
- `--warning-default` is commented out in light (`light.css:48`) (fact B-039).

### 3.6 What this means for a token pipeline (analysis, not a Supabase claim)

- The inputs and the stepped scales are plain values: they map one-to-one onto DTCG tokens (`number`, `color`) in one set per theme.
- The 34 roles are formulas evaluated by the browser at run time (CSS `calc()`, `clamp()`, `min()` and relative colour syntax). A non-browser platform (WinForms, .NET MAUI, Android, iOS) cannot evaluate CSS, so a build step must compute every role per theme to a literal (as `facts_query.py` fact B-001 already does by hand in Python for the hexes in the design reference). Whether DTCG itself can express these formulas is answered in section 1.
- Supabase's own web build needs no compilation of roles: shipping the CSS (inputs + formulas) keeps runtime theme switching in the browser exactly as Supabase does it.

## 4. What this means for Oxygen (options)

This section is analysis built on the facts above, not a sourced claim. Effort, risk and maintenance ratings are estimates.

### 4.1 What the facts already settle

1. **Exchange format: DTCG 2025.10 (Format + Color).** It is stable, free to implement under the W3C FSA, and read or written by Figma, Penpot, Style Dictionary and Terrazzo (sections 1.1, 2.4). It stores OKLCH natively with a `hex` fallback (section 1.3), which fits Supabase's OKLCH model and sRGB-only platforms such as WinForms.
2. **"Switch to a different system" maps onto the Resolver Module.** A modifier `system` (supabase, ...) plus a modifier `mode` (light, dark) gives every combination in one file. The count is the product of contexts, so 2 x 2 = 4 (section 1.6). Because a modifier cannot reference another modifier, each context lists the sets it needs, as in issue #381. Adding, removing or changing a system means editing one context and its sets, not product code.
3. **Formulas need a build step.** DTCG has no expressions (section 1.5), while Supabase derives 34 roles from about a dozen inputs (section 3). Something must compute literal values for each resolution, or the formulas stay in tool-specific `$extensions`.
4. **C# and XAML must be written by Oxygen.** No tool here ships a C# (WinForms) or .NET MAUI `ResourceDictionary` output, and no widely used npm or NuGet generator exists (sections 2.1, 2.2, 2.4). This cost is the same whichever generator is chosen.
5. **Xadd-in needs a variable-free CSS output.** Its ETL HTML runs in the legacy `WebBrowser`: "HTML/CSS limited to IE-compatible markup; no CSS variables, no modern layout" (`Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:893`). Supabase's CSS, with `var()`, `oklch()` and relative colour syntax, cannot run there. The pipeline needs a "literal CSS" output (hex values) next to the modern CSS.

### 4.2 Decision A: where Supabase's formulas live

| Option | What it is | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| A1. Derive step that writes literals (recommended) | An Oxygen-owned script ports the 34 formulas of `supabase/packages/ui/build/css/source/semantic.css:144-266` once, with that file and line cited. For each resolution it evaluates them from the inputs and writes DTCG sets with literal OKLCH and `hex` values. | M | Low: the expected hexes for light, dark and classic-dark are already computed in the design reference (facts B-009..B-028, B-M1-001, B-M1-002) and work as golden tests | Any DTCG tool and any platform reads plain values. The formulas live in one place. | Re-port when Supabase changes `semantic.css`. A pin diff shows exactly when. |
| A2. A1, plus the formula kept in `$extensions` | As A1, but every derived token also records its formula, for example `"$extensions": {"org.oxygen.formula": "..."}`. Allowed by Format 5.2.3; other tools ignore it. | M+ | Low | Traceability next to each value | Two representations to keep in step (code and annotation) unless one is generated from the other |
| A3. A formula language (TokenScript, or Tokens Studio math) | Ship the formulas with the tokens and interpret them | M-L | High: TokenScript calls itself "an early public release" (MPL-2.0); Tokens Studio math is "not mentioned in" the DTCG spec | Closest to Supabase's live model | Tied to one vendor's non-standard language |

Recommendation: **A1**. A2 is optional later. A3 is not advised until DTCG adopts computed values (issues #81, #224, #238 are still open questions, section 1.5). Trade-off: baking values removes Supabase's live contrast knob (`--contrast`, `supabase/packages/ui/build/css/source/semantic.css:33-57`) unless a contrast context is added as another modifier.

### 4.3 Decision B: which generator

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| B1. **Terrazzo 2.11** + Oxygen plugins (C# WinForms, literal CSS, later MAUI XAML / Flutter) | M: two plugins through the documented `transform` / `build` API | Medium: smaller community (499 stars; about 309k weekly CLI downloads); Swift and Android plugins experimental; no Flutter or Android XML | Implements the resolver today, including `listPermutations()` and CSS `permutations` mapped to `[data-...]` selectors or media queries, so system x mode switching comes from the standard file | Low to medium: lockstep releases, active (2026-11-27) |
| B2. **Style Dictionary 5.8** + Oxygen custom formats + an Oxygen resolver layer until issue #1590 ships | M+: the formats, plus a resolver parser and a build loop (a production user reports "Around 180 lines with validation") | Low to medium: largest community (about 2.83M weekly downloads, Apache-2.0); 2025.10 support still partial | Most built-in native outputs (Android XML, Compose, Swift, Flutter) for future mobile work | Medium: the resolver layer is thrown away when core support lands; the API design is already agreed in #1590 |
| B3. Oxygen's own generator (for example in Python, the language of the owner's existing tools) | L: re-implements alias resolution (curly braces and JSON Pointer), `$extends`, resolver order and validation | High: drift from the spec, no community | Full control, no Node.js | High |

Recommendation: **B1, with the source kept tool-neutral.** The owner's new requirement, letting users switch to a different system, is exactly what the resolver standardises, and Terrazzo is the only maintained open-source generator found that implements it today. The C# output has to be written in every option anyway. Because Oxygen's source is plain DTCG plus a `.resolver.json`, moving to B2 later costs only the Oxygen plugins. Re-check when Style Dictionary closes issue #1590. Choose **B2** instead if built-in Android XML, Flutter or Swift class outputs become urgent before Terrazzo grows them.

### 4.4 Before and after: changing a colour, adding a system

**Before (verified in Xadd-in today).** Colours are hand-written C# fields in separate palettes:
- `public static readonly Color AccentPrimary = Color.FromArgb(33, 115, 70);` (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:117`) is repeated as `AccentExcelGreen` (`Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:80`).
- The warning role is `Color.FromArgb(240, 164, 0)` in `DialogTheme.cs:118` and `LogViewerPanel.cs:85`, but `Warning: #FFB900` in the ETL CSS palette (`Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28`).
- The palette is light-only: "light theme — matches Office 365 / Win 11" (`DialogTheme.cs:46`).

So changing the warning colour means finding every copy by hand, and offering a second system means rewriting every palette in every product.

**After (proposed).**
- Oxygen holds `systems/supabase/inputs.tokens.json`, `systems/supabase/light.tokens.json`, `systems/supabase/dark.tokens.json` and one `oxygen.resolver.json` with modifiers `system` and `mode`.
- The derive step computes the 34 roles for each resolution. The generator then writes:
  - a C# file for Xadd-in, holding semantic roles only (for example `Warning`, `Primary`, `Border`), one set of values per resolution;
  - modern CSS for web products, one block per resolution under `[data-system="..."][data-mode="..."]`;
  - literal-hex CSS for the IE `WebBrowser`.
- To **change a colour**, edit one input, regenerate, run the tests, and every product picks it up.
- To **add a system**, add its folder and one context in the `system` modifier. Each product's appearance menu lists the new context with no code change, provided the system fills the same role contract.
- To **remove a system**, delete the context. A completeness test fails if any product still names it.
- Native controls stay native. The generated roles only feed the custom-drawn surfaces and the colour properties of native controls (the owner's NATIVE FIRST rule).

### 4.5 Tests the standard makes possible (rule 4)

- Validate every token file against `https://www.designtokens.org/schemas/2025.10/format.json` and the resolver against `.../resolver.json`. `tz check` also validates DTCG.
- Golden values: derived hexes must equal the design reference's computed hexes for light, dark and classic-dark (facts B-009..B-028, B-M1-001, B-M1-002, method B-001).
- Completeness: every resolution (product of contexts) defines every role in the role contract, with no unresolved alias.
- Edge cases already known at the pin:
  - lightness above 1 clamps to white in light (B-012..B-014);
  - on-colour ink slightly outside sRGB (B-028), which needs the `hex` fallback rule (Style Dictionary uses `hex` "as a fallback when the color is out-of-gamut for sRGB", v5.3.0);
  - translucent roles (B-015..B-017, B-022) need opaque composites for platforms that cannot blend over a parent, so the plate must be chosen per platform (that WinForms controls do not reliably blend a translucent BackColor over their parent is unverified, general knowledge);
  - `:root` differs from `dark.css` (B-006);
  - inputs a theme omits fall back to `:root` (classic-dark `--field-alpha`, B-M1-002).

## 5. Open questions

1. **Node.js at build time.** Terrazzo and Style Dictionary need Node.js, and Style Dictionary 5 needs Node.js 22 or later. Is a Node build step acceptable inside Oxygen, or must the pipeline be Python-only? A Python-only pipeline points to B3, which is the riskiest option.
2. **Web runtime model.** For the web, should products ship Oxygen's baked CSS (one block per resolution), or keep Supabase's live `semantic.css` so the contrast knob stays adjustable at run time? The second keeps a second copy of the formulas: Supabase's, not Oxygen's.
3. **Role contract.** A second design system can only plug into the `system` modifier if it fills the same semantic roles. Who owns the role list (34 Supabase roles, a subset, or a superset), and what happens when a system lacks a role (GAP rule: borrow and record)?
4. **Office themes to modes.** The owner chose to follow Office's light/dark theme. Office offers more themes than two. Their mapping to `mode` contexts is not covered here.
5. **Translucent roles on desktop.** Which plate do opaque composites use on WinForms: canvas, card or popover? The design reference computes both canvas and card (B-001).
6. **Style Dictionary resolver timing.** Issue #1590 has an agreed design but no release. Re-check before committing to B1 or B2 for mobile work.
7. **Facts not re-verified here.** The Xadd-in facts F-029..F-124 in `facts_query.py` are "gathered only". This file re-checked only the lines it cites (`DialogTheme.cs:46,117-118`, `LogViewerPanel.cs:80,85`, `EtlStyles.cs:28`, `MBIXADDIN_UI_AUDIT.md:893`).
8. **Unopened sources.** The Tokens Studio "Themes (pro)" page was seen only as a search snippet. The paid-feature list itself was opened (pro-licence page).
