---
name: localization
description: Use when screens must work in more than one language, region or script. Checks text expansion, regional variants, date, number and currency formats, ICU plural rules, right-to-left layouts and truncation, runs pseudo-localization, and returns an overflow report with fixed layouts per locale. Used by the UX Writer (Design).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Localization

## Purpose

Make sure every screen works in every market the product serves: text fits, formats are correct, plurals are right, right-to-left layouts mirror properly, and nothing is cut off.

## When to use

- The brief lists more than one locale or market.
- "Will this work in <language>?", "check overflow", "RTL support".
- Before handoff of any screen with text, numbers, dates or currency.

## Inputs

- Figma screens (links) and the copy deck.
- Locales in scope (from the brief or references).
- Existing translations, if any.
- Connectors: **Figma** (to duplicate frames and test layouts). If missing, say "Missing connector: Figma" and return the overflow analysis based on character counts and component limits only.

## Method

1. **Check connectors** and read the locale list.
2. **Pseudo-localize:** duplicate key frames and replace strings with pseudo-text (accented characters, about 35% longer, wrapped in brackets: `[Ŝàvé çĥàñĝéš ~~~]`). This reveals hardcoded strings, truncation and concatenation.
3. **Expansion test:** for each locale, apply its expansion factor (table below) or real translations; check each text container.
4. **Formats:** replace dates, numbers, currencies, addresses, names and phone numbers with locale-correct examples.
5. **Plurals and gender:** check strings with counts or variables against ICU plural categories for each language.
6. **RTL:** for right-to-left locales, mirror the layout and check the rules below.
7. **Truncation:** check each truncated element against the truncation rules.
8. **Fix layouts** using component properties and auto layout (wrap, stack, grow), never one-off overrides; log a library gap if a component can't adapt.
9. **Report** issues per locale with severity and the fix applied or proposed.

## Knowledge

### Text expansion (approximate, relative to English)

| Source string length | Expansion |
| --- | --- |
| Up to 10 characters | 200–300% |
| 11–20 | 180–200% |
| 21–30 | 160–180% |
| 31–50 | 140–160% |
| 51–70 | 151–170% |
| Over 70 | about 130% |

Languages that commonly expand a lot include German, Finnish, French, Portuguese, Russian, Greek. CJK languages are usually shorter in characters but need larger line height and font sizes. Languages like Thai and Hindi need taller line boxes for diacritics and stacked glyphs.

### Regional variants

- Language ≠ locale: pt-BR vs pt-PT, es-ES vs es-MX, en-US vs en-GB, fr-FR vs fr-CA, zh-Hans vs zh-Hant.
- Differences: vocabulary, spelling, formality (tu/vous, du/Sie), date and number formats, currency, measurement units, address formats, legal text.

### Formats

| Item | Rule |
| --- | --- |
| Dates | Use locale formatting (CLDR / Intl), never hand-built strings. 03/04 means 4 March or 3 April depending on locale; prefer unambiguous formats ("4 Mar 2026"). Week starts on Sunday, Monday or Saturday depending on locale. |
| Times | 12- vs 24-hour clock; time zones shown when relevant. |
| Numbers | Decimal and grouping separators vary (1,234.56 / 1.234,56 / 1 234,56 / 12,34,567.89). Different digit systems (Arabic-Indic, Devanagari). |
| Currency | Symbol position and spacing vary (€10 / 10 € / 10,00 €); use ISO codes where ambiguous; decimals vary by currency (0, 2 or 3). |
| Percent | 50% / 50 % / %50. |
| Names | Given/family order varies; don't require two names; support long and single names. |
| Addresses and phone numbers | Use country-specific formats and validation; never assume postcode or state fields. |
| Units | Metric vs imperial by locale. |

### ICU plural rules

- Plural categories: `zero`, `one`, `two`, `few`, `many`, `other`. English uses one/other; Arabic uses all six; Polish and Russian use one/few/many/other; Japanese and Chinese use only other.
- Write messages as ICU MessageFormat: `{count, plural, one {# file} other {# files}}`.
- Never concatenate strings ("You have " + n + " files"); word order changes by language.
- Select for gender or variants: `{gender, select, female {…} male {…} other {…}}`.

### RTL layouts (Arabic, Hebrew, Persian, Urdu)

- Mirror the layout: navigation, alignment, progress direction, back/forward arrows, chevrons, sliders.
- Do **not** mirror: logos, media playback controls, clocks, numbers, phone numbers, code, icons that represent real-world objects (for example a check mark).
- Use logical properties (start/end, not left/right) in specs.
- Bidirectional text: Latin words and numbers inside RTL text keep their own direction.
- Check icon + text order and text alignment in components.

### Truncation rules

- Never truncate: primary actions, error messages, legal text, prices and amounts, names in confirmations.
- Prefer wrapping to truncation; allow 2–3 lines for labels.
- When truncating: ellipsis at the end (middle for file names or IDs), full text available via tooltip or detail view and to screen readers.
- Set max lines per component from the design system.

### Pseudo-localization

Accented characters (finds encoding problems), padding to about +35% (finds overflow), brackets (finds truncation and concatenation), RTL pseudo-locale (finds mirroring problems).

## Output

**Overflow report** per locale:

| Locale | Screen / element | Issue (overflow, truncation, format, plural, RTL) | Severity | Fix (applied / proposed) | Library gap? |

Plus: **fixed layouts per locale** in Figma (links to frames named `Screen / State / Locale`); a list of strings needing ICU plural or select formats; formats checklist per locale.

## Quality checklist

- [ ] Pseudo-localization was run on every key screen.
- [ ] Every locale in scope was checked with its expansion factor or real translations.
- [ ] No concatenated strings; plurals use ICU.
- [ ] Dates, numbers and currency are locale-correct.
- [ ] RTL mirroring follows the do / don't rules.
- [ ] No truncation of actions, errors, legal text or amounts.
- [ ] Fixes use component properties and auto layout, not one-offs.

## References

Read from `references/`:
- `locales.md`: markets and locales in scope, with priority.
- `translation-glossary.md`: approved translations of product terms.
- `regional-legal-text.md`: market-specific required wording.
- `fonts-and-scripts.md`: the design system's font support per script.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
