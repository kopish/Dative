# Rules Overview

This document summarizes implemented rule families. The full normative coverage per Orthography 2019 will be expanded.

## Normalization
- NFC normalization, apostrophes unified to U+02BC (ʼ).
- Whitespace collapsed.

## Surname rules (initial)
- Indecclinable: endings `-енко`, `-о` (default), listed exceptions in YAML.
- Masculine consonant-final: +а, +у, +а, +ом, +і, +е.
- Feminine on -а: -а→и/і/у/ою/і/о.
- Feminine on -я: -я→ї/ї/ю/єю/ї/є.
- Hyphenated: decline both parts.

## First names (initial)
- Specific mappings in `rules/firstnames.yaml` for notable cases: Іван, Микола, Олег, Юрій.
- Generic masculine consonant-final as above; feminine -а/-я as above.

## Patronymics (initial)
- Male: `-ович/-йович/-евич` → noun-like: NOM, GEN +а, DAT +у, ACC +а, INS +ем, LOC +у, VOC NOM.
- Female: `-івна/-ївна/-евна` → feminine -а pattern.

## Locative variants
- Default follows modern standard as per entries in firstnames table where specific.

## Exceptions & Indeclinables
- `rules/exceptions.yaml` and `rules/indeclinable.yaml` provide overrides. Add entries to force indeclinable or pick a pattern.

