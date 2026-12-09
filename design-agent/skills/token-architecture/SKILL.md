---
name: token-architecture
description: Use when tokens need auditing, a new token is proposed, or theming and modes are involved. Reads tokens from Figma variables or the repo's token files, checks tiers (primitive, semantic, component), W3C DTCG format, theming and modes, and naming, and returns token audits and proposals. Used by the Design System Designer (tokens), and inside component-design.
user-invocable: false
metadata:
  version: "1.0.0"
---

# Token architecture

## Purpose

Keep the token system coherent and scalable, so every design decision is expressed once, named by purpose, and works in every theme and mode, in Figma and in code.

## When to use

- "Audit our tokens", "do we need a new token?", "set up dark mode", "are Figma and code tokens the same?".
- When `ds-linting` or `code-sync` finds a token gap or repeated misuse.
- Inside `component-design`, when a new component needs component tokens or a semantic token that doesn't exist.
- Before adding a theme, brand or density mode.

## Inputs

- Figma variables (collections, modes, scopes, aliases) and/or the repo's token files.
- The source of truth setting (`ds-linting/references/source-of-truth.md`).
- The gap or request that triggered the audit.
- Connectors: **Figma** (variables) and/or **GitHub** (token files). If one is missing, say "Missing connector: <name>" and audit the connected source only.

## Method

1. **Check connectors** and read the source of truth setting.
2. **Export tokens** from Figma variables (all collections and modes) and/or parse the repo's token files.
3. **Normalise** both into one list: name, tier, type, value per mode, alias target, scope, description.
4. **Audit tiers:** primitives aren't used directly in components or screens; semantic tokens alias primitives; component tokens alias semantic ones.
5. **Audit naming** against the convention.
6. **Audit modes:** every semantic token has a value in every mode; contrast holds in every mode (text and UI pairs).
7. **Find problems:** duplicates (same value and role, different names), orphans (unused), dead aliases, hardcoded values inside the token set, inconsistent scales, missing scopes.
8. **Compare Figma vs repo** (if both): missing on one side, value differences, name differences.
9. **Write proposals** for gaps: name, tier, type, value per mode, alias, scope, description, rationale, migration.
10. **Return** the audit and proposals. For a gap blocking current work, name the token to use now (an existing semantic token, or the proposed one in the library branch). Merging and publishing go to the library owners' review; they never block the run.

## Knowledge

### Reading tokens

- **Figma variables:** collections (for example Primitives, Semantic, Component), modes per collection (light/dark, brand A/B, compact/comfortable), aliases (a variable referencing another), scopes (which properties it can be applied to), code syntax (the name used in code).
- **Repo token files:** usually JSON or YAML in DTCG or a tool-specific format, transformed into platform outputs; may be split by tier, theme or brand.

### Tiers

| Tier | Purpose | Example names | Used by |
| --- | --- | --- | --- |
| Primitive (reference, global) | The raw palette and scales | `color.blue.500`, `space.4`, `font.size.300` | Only semantic tokens |
| Semantic (system, alias) | Meaning and role | `color.text.primary`, `color.surface.raised`, `color.border.critical`, `space.inset.md` | Screens and components |
| Component | Component-specific decisions | `button.primary.background.hover` | That component only |

Rules: aliases flow down the tiers only (component → semantic → primitive); semantic names describe purpose, never appearance (`color.text.critical`, not `color.text.red`).

### W3C DTCG format

```json
{
  "color": {
    "text": {
      "primary": {
        "$type": "color",
        "$value": "{color.neutral.900}",
        "$description": "Default text on default surfaces"
      }
    }
  },
  "space": {
    "inset": {
      "md": { "$type": "dimension", "$value": "16px" }
    }
  }
}
```

- Properties start with `$`: `$value`, `$type`, `$description`, `$extensions`, `$deprecated`.
- Aliases use curly braces: `{group.token}`.
- Types: color, dimension, fontFamily, fontWeight, duration, cubicBezier, number, and composite types (typography, shadow, border, transition, gradient, strokeStyle).
- Groups nest; a `$type` on a group is inherited.

### Theming and modes

- Modes swap the values of semantic tokens; names stay the same.
- Light/dark: every semantic colour has both values; check contrast in both.
- Brands: primitives or semantic values vary per brand; components never change.
- Density: spacing and size tokens vary per density mode.
- High contrast: optional mode with stronger borders and text.

### Naming

Pattern: `category.property.concept.variant.state` (for example `color.background.action.primary.hover`).
- Lowercase, dot-separated (or the team's separator); consistent order; no abbreviations unless standard.
- t-shirt scales (xs, sm, md, lg, xl) or numeric scales (100–900), used consistently.
- No values in names (`space.16`) at the semantic tier.

## Output

**Token audit:** summary (count per tier, issues by type) · tier violations · naming violations · mode gaps and contrast failures · duplicates and orphans · Figma ↔ repo differences.
**Token proposals:** a table (name, tier, type, value per mode, alias, scope, description, rationale, migration) plus the DTCG JSON snippet.
Proposals are listed under "Library owner review", not "Decisions needed".

## Quality checklist

- [ ] Both sources were read where they exist; differences listed.
- [ ] Every semantic token has a value in every mode.
- [ ] Contrast was checked in every mode.
- [ ] Proposals follow the naming convention and DTCG format.
- [ ] Nothing was changed directly; proposals only.

## References

Read from `references/`:
- `token-conventions.md`: the team's naming pattern, tiers and scales.
- `themes-and-modes.md`: brands, themes and modes supported.
- `token-pipeline.md`: where token files live and how they're transformed.
- Also `skills/ds-linting/references/source-of-truth.md`.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
