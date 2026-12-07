---
name: synthetic-data
description: Use after a prototype is built, to fill it with realistic, locale-aware datasets per persona and an edge-case catalogue (very large, zero and negative values, high-precision numbers, long names, Unicode, missing images), so the prototype behaves like real use. Used by the Design Engineer (code prototypes) and the UX Designer (Figma Make prototypes).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Synthetic data

## Purpose

Make prototypes honest. Real-looking data reveals layout breaks, unclear states and wrong assumptions that tidy placeholder data hides. All data is synthetic: never real personal data.

## When to use

- After `code-prototyping` or `figma-make-prototyping`.
- Before usability tests (persona datasets) and before visual QA (edge cases).
- Any time a design uses only "happy" placeholder content.

## Inputs

- The prototype and its data model (entities, fields, types, constraints).
- Personas and segments (from the brief or the insight repository).
- Locales in scope.
- Connectors: none required. Optional: **analytics** (real distributions such as typical list lengths, value ranges), **GitHub** (to commit fixtures). If analytics is missing, say "Missing connector: analytics. Distributions are estimated" and estimate.

## Method

1. **Check connectors** and read the data model.
2. **Profile real distributions** (aggregates only, never records): typical counts, value ranges, text lengths, proportion of missing fields.
3. **Build a baseline dataset** that matches those distributions.
4. **Build one dataset per persona**, matching their situation (for example a new user with nothing yet, a power user with hundreds of items, a user in another locale).
5. **Apply the edge-case catalogue** as a separate "stress" dataset.
6. **Localise** each dataset for its locale: names, addresses, formats, scripts.
7. **Load into the prototype** (fixtures for code; structured data for Make) with a switcher.
8. **Walk through every screen** with each dataset and note what breaks; hand breaks back as findings.

## Knowledge

### Edge-case data catalogue

| Category | Values to include |
| --- | --- |
| Very large values | Maximum allowed amounts and counts; 7+ digit numbers; 1,000+ items in a list; very large file sizes |
| Zero | 0 amounts, 0 items (empty states), 0% |
| Negative values | Negative balances, refunds, deltas; how the minus sign and colour render |
| High precision | Many decimal places; values that round differently (0.005); very small non-zero values |
| Long text | 60+ character names; 200+ character titles; long unbroken strings (emails, URLs, IDs) with no spaces |
| Short text | 1-character names; single-word titles |
| Unicode | Accents (José, Zoë), non-Latin scripts (Ελληνικά, 日本語, العربية, हिन्दी), emoji, combining characters, right-to-left text, mixed-direction text |
| Names | Single name only; multiple family names; hyphens and apostrophes (O'Brien); names in different orders |
| Missing data | Null optional fields; missing images and avatars (fallback); missing descriptions |
| Broken media | Images that fail to load; extreme aspect ratios; very small or very large images |
| Dates and times | Today, yesterday, far past, far future, leap day, time zone boundaries, daylight-saving changes |
| Status | Every status value an object can have, including rare ones (suspended, expired, pending) |
| Volume | 1 item, 2 items (plural), page-boundary counts (for example exactly 20 when pages hold 20), many pages |
| Concurrency | Items updated by someone else; stale timestamps |

### Datasets per persona

- Derive from real segments: "New user: 0–2 items, no history"; "Power user: 500 items, long names, many statuses"; "Locale persona: non-default locale, local formats, different script".
- Each dataset documents the persona it serves and the source of its distributions.

### Locale-aware formats

- Format dates, numbers and currencies with the locale's rules (CLDR / Intl), not hand-written strings.
- Use realistic local names and addresses (synthetic), local phone formats, local currency with correct decimals.
- Include at least one RTL dataset when RTL locales are in scope.

### Safety rules

- Never copy production records, even "anonymised" ones, into prototypes.
- Avoid real people's names for public figures; avoid offensive or culturally sensitive content.
- Generated identifiers must not collide with real ones (use reserved test ranges where they exist).

## Output

- **Datasets:** baseline, one per persona, one stress dataset, per locale; as fixtures (code) or structured data (Make), loaded into the prototype.
- **Dataset guide:** name, persona, source of distributions, how to switch.
- **Breakage notes:** screen, dataset, what broke, severity. Sent back through the Design Lead to the owner: UI Designer (layout), UX Writer (text), or Design Engineer / UX Designer (prototype).

## Quality checklist

- [ ] No real personal data.
- [ ] Distributions are based on real aggregates, or labelled as estimates.
- [ ] Every catalogue category is covered in the stress dataset.
- [ ] Each persona has its own dataset.
- [ ] Formats are locale-correct.
- [ ] Every screen was viewed with every dataset.

## References

Read from `references/`:
- `data-model.md`: entities, fields, constraints and allowed values.
- `segments.md`: segment distributions (aggregates).
- `test-data-rules.md`: the team's rules for test data (reserved ranges, forbidden content).
- `domain-values.md`: domain-specific value ranges and statuses.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
