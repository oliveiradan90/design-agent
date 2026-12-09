---
name: ds-preflight
description: Use before building any prototype, to check the designs against the design system library in Figma and code. Runs ds-linting, reads the Code Connect map to confirm every component has a coded counterpart, separates blocking issues from warnings, and logs library gaps. Returns a pass/fail report. Used by the Design System Designer (Prototype, before the build gate).
user-invocable: false
metadata:
  version: "1.0.0"
---

# Design system preflight

## Purpose

Make sure a prototype is built from parts that exist in both Figma and code, so it is honest about what can ship. Fix issues before building, not after.

## When to use

- Always, as the Design System Designer's step in the Prototype phase, before the build question is asked.
- Before Deliver, if no preflight has run on the final designs.

## Inputs

- Figma links for every screen and state to prototype.
- The source of truth setting (from `ds-linting` references).
- Accepted exceptions from the decision log.
- Connectors: **Figma** (required: library, variables, Code Connect map). **GitHub** (component code, to confirm the coded library). If Figma is missing, say "Missing connector: Figma. Cannot run preflight" and return FAIL (not run). If GitHub is missing, say "Missing connector: GitHub. Code parity checked through Code Connect only".

## Method

1. **Check connectors.**
2. **Run `ds-linting`** (load `design-agent:ds-linting`) on every frame in scope. Collect its violations.
3. **Inventory the components used:** for each instance, record the library component, variant and properties.
4. **Check the Code Connect map:** for each component used, is there a mapped code component? Do the variant and property names map to code props?
5. **Check code parity** (if GitHub is connected): does the mapped code component exist on the main branch, and does it support the variant used?
6. **Classify each issue** as blocking or warning with the table below.
7. **Log library gaps:** components or variants used or needed with no library or code counterpart.
8. **Decide PASS / FAIL:** FAIL if any blocking issue remains that is not an accepted exception.
9. **Return** the report. Do not build. The Design Lead asks the designer how to proceed and how to build.

## Knowledge

### Library structure in Figma and code

- **Figma:** published library file(s) → components and component sets (variants) → properties (variant, boolean, instance-swap, text) → variables (tokens) in collections with modes (themes, densities) → styles (text, effects, grids).
- **Code:** component package → components with props → token package (generated from the token source) → Storybook stories documenting variants and states.
- **Bridge:** the Code Connect map links each Figma component (node) to a code component, and maps Figma properties to code props.

### Code Connect map

- Read it with the Figma connector's Code Connect tools.
- Check: component mapped? props mapped? Figma variants with no code prop value? Code props with no Figma property (fine if internal)?
- An unmapped component is a warning when the prototype is built in Figma Make, and blocking when it is built in code (there is nothing to import).

### Blocking vs warning

| Issue | Severity |
| --- | --- |
| Detached instance of a library component | Blocking |
| Local component used instead of a library one (one-off) | Blocking |
| Hardcoded colour, type or spacing where a token exists | Blocking |
| Component with no code counterpart (for a code prototype) | Blocking |
| Variant not supported in code | Blocking for a code prototype; warning for Figma Make |
| Off-scale spacing | Warning (blocking if more than 5 instances on one screen) |
| Deprecated component or token still used | Warning (blocking if removed in code) |
| Unmapped Code Connect props | Warning |
| Naming that breaks layer conventions | Warning |
| Accepted exception in the decision log | Info (not counted) |

### Reading ds-linting reports

Each violation has: rule, location (node), what was found, the correct token or component, severity. Group by rule to spot systemic issues (for example a whole flow using the wrong text style) and report the group once, with a count.

### Logging library gaps

Per gap: need, where it's used, closest existing component, why it doesn't fit, Figma status (exists / missing), code status (exists / missing / differs), next step (use closest, compose, extend, new component through `component-design`, or backlog with a stand-in). Never grant a one-time exception; only standing exceptions count. Gaps go to the decision log, and the Design System Designer closes them without a gate.

## Output

**Preflight report:**
```
Result: PASS | FAIL
Blocking: n · Warnings: n · Accepted exceptions: n
Blocking issues: [rule · node link · found · fix]
Warnings: [grouped by rule, with count]
Code Connect coverage: x of y components mapped
Library gaps: [need · closest · Figma status · code status · proposal]
Recommendation: fix in Design first | proceed with warnings logged
```

## Quality checklist

- [ ] `ds-linting` was run on every frame in scope.
- [ ] Every component used was checked against the Code Connect map.
- [ ] Blocking vs warning follows the table.
- [ ] Accepted exceptions were not counted.
- [ ] Library gaps were logged with a proposal.
- [ ] No build started in this pass.

## References

Read from `references/`:
- `preflight-rules.md`: the team's own blocking/warning thresholds (override the table).
- `code-connect.md`: where the Code Connect files live and how they're maintained.
- `component-package.md`: the coded component library's package name and docs location.
- Also read `skills/ds-linting/references/source-of-truth.md`.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
