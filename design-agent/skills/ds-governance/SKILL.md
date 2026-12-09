---
name: ds-governance
description: Use for the health of the design system over time. Keeps the Figma library and the repo in sync, applies the contribution model, semantic versioning and changelogs, manages deprecation, reads usage analytics and detects duplicates, and produces a monthly health report and deprecation proposals. Used by the Design System Designer (governance).
user-invocable: false
metadata:
  version: "1.0.0"
---

# Design system governance

## Purpose

Keep the design system healthy, trusted and in sync across design and code, so teams keep using it instead of working around it.

## When to use

- Monthly health report.
- "Are Figma and code in sync?", "what should we deprecate?", "who uses this component?", "write the changelog".
- When linting finds a Figma/repo mismatch or repeated library gaps.

## Inputs

- The Figma library (components, variables, styles, usage analytics) and the repo (components, tokens, changelog, releases).
- Library gaps and exceptions logged across initiatives (decision logs).
- Connectors: **Figma** (library and analytics) and **GitHub** (repo, releases, issues). If one is missing, say "Missing connector: <name>" and report only the side that is connected, marking sync status "unknown".

## Method

1. **Check connectors** and read the source of truth setting and the contribution rules.
2. **Sync check:** compare Figma and code: components (exists on both sides, variants vs props), tokens (names and values per mode), and documentation (usage notes vs Storybook).
3. **Usage analytics:** instance counts and adoption per component (Figma library analytics); import counts in code; detach rates.
4. **Duplicate detection:** components or tokens with the same purpose and near-identical structure or value.
5. **Gap analysis:** collect library gaps from recent decision logs; cluster repeated needs.
6. **Deprecation candidates:** low usage, duplicates, replaced components, high detach rate.
7. **Versioning and changelog:** classify pending changes with semantic versioning; draft changelog entries.
8. **Write the monthly health report** and **deprecation proposals.**
9. **Return** everything as proposals. Library owners decide. Repeated gaps that the owners accept as contributions go to `component-design`.

## Knowledge

### Keeping Figma and the repo in sync

- One source of truth per artefact (set in references); the other is generated or reviewed against it.
- Tokens: a single token source → generated to code and synced to Figma variables.
- Components: Code Connect mappings keep Figma components linked to code; variant names match prop values.
- A sync check on every library release; drift is logged as issues with an owner.

### Contribution model

| Step | What happens |
| --- | --- |
| Propose | Anyone submits a need (problem, use cases, evidence of reuse in at least 2 places) |
| Triage | Library owners decide: existing solution, extend a component, new component, or decline |
| Design | Explore within the system; review with owners; accessibility built in |
| Build | Code and Figma together; tokens only; Storybook stories; Code Connect |
| Document | Usage guidance, do and don't, accessibility notes |
| Release | Versioned, changelog, announcement |

Contribution types: fix, enhancement, new variant, new component, new pattern.

### Semantic versioning and changelogs

- **MAJOR:** breaking changes (removed or renamed components, props or tokens; changed behaviour).
- **MINOR:** new components, variants, props or tokens, backward compatible.
- **PATCH:** bug fixes and visual fixes with no API change.
- Changelog entry: version · date · Added / Changed / Deprecated / Removed / Fixed · migration notes · links.
- Figma library publishes are labelled with the same version as code.

### Deprecation

1. Propose with reason, replacement and usage data.
2. Mark as deprecated (Figma: prefix or description; code: deprecation warning; tokens: `$deprecated`).
3. Announce with a migration guide and a removal date (usually at least one minor release or one quarter later).
4. Track remaining usage; help teams migrate.
5. Remove in the next major release.

### Usage analytics

- Adoption: % of product files or screens using library components vs local ones.
- Instance count and trend per component; detach rate per component (a high detach rate means the component doesn't fit real needs).
- Code: import count per component; custom components that duplicate library ones.

### Duplicate detection

- Components: similar names, the same structure (layers, auto layout), the same purpose in usage notes.
- Tokens: identical values with the same role; aliases that resolve to the same primitive with overlapping scopes.
- Patterns: local components across product files that solve the same need (repeated library gaps).

### Health metrics

Adoption rate · detach rate · Figma ↔ code parity (% of components mapped and in sync) · token parity · open contributions and time-to-triage · deprecated components still in use · accessibility issues per component · documentation coverage.

## Output

**Monthly health report:** headline · health metrics with trend · sync status (Figma ↔ repo) · top detached components · duplicates · repeated gaps · contributions status · pending releases (version, changelog draft) · risks.
**Deprecation proposals:** item · reason · usage · replacement · migration guide · proposed timeline.
All proposals are listed under "Library owner review", not "Decisions needed"; they never block the run.

## Quality checklist

- [ ] Both sides compared, or the missing side named.
- [ ] Every deprecation has a replacement, usage data and a timeline.
- [ ] Version bumps follow semver rules.
- [ ] Repeated gaps are surfaced as contribution proposals.
- [ ] Nothing is deprecated or removed without the library owners' review.

## References

Read from `references/`:
- `governance-model.md`: owners, contribution process, review cadence.
- `release-process.md`: how library and code releases are versioned and announced.
- `deprecation-policy.md`: notice periods and communication channels.
- `analytics-access.md`: how to access Figma library analytics and code usage data.
- Also `skills/ds-linting/references/source-of-truth.md`.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
