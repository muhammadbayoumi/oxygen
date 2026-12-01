## Need

Which product's pull request needed this, and what Oxygen lacked or had wrong.

## Native-first translation

Which native control on each platform, and which roles make it look right. "None" for tooling.

## Source

`repo/path@sha:line`, or an official URL with the quoted snippet, for every value and every rule.

## Licence and reason

The licence as the source writes it, where it was read, and why this source (the gap rule).

## Portability

Would it read the same in any product? A product's own facts stay in that product's record.

## Owner decision needed?

An admission, a mandate, a contrast ruling: each one is a `decisions/` file quoting him, in this
pull request.

## Version

The kind recorded with `python -I tools/oxygen.py intent`, and why it is that kind. CI checks the
entry and the version against main.
