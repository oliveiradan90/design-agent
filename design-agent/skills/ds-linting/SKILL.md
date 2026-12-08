---
name: ds-linting
description: Use whenever a Figma file, prototype or pull request must be checked against the design system. Reads the rules from the connected source of truth (Figma library or GitHub repo), finds detached instances, hardcoded colours, off-scale spacing and naming violations, checks that each component is the right one for the job and is used as its documentation allows, names the right token or component for each finding, and leaves lint comments in Figma and on PRs. Used by the Design System Designer for the always-on design system checks, and inside ds-preflight and component-design.
user-invocable: false
metadata:
  version: "0.3.0"
---

# Design system linting

## Purpose

Catch design system drift where it starts, by checking work against the rules the team has already defined: not only that library components and tokens are used, but that the **right** component is used, **the way its documentation says**. Never invent rules. Every violation comes with the exact token or component that fixes it.

## When to use

- After every Design, Prototype and Deliver output (always-on check, run by the Design System Designer).
- Inside `ds-preflight` before a prototype is built, and inside `component-design` on a new component.
- "Lint this file", "check this PR", "any hardcoded values?", "is this the right component here?".

## Inputs

- What to lint: Figma file and nodes, or a repo branch or PR.
- The source of truth: `references/source-of-truth.md` (this skill's references folder).
- Accepted exceptions from the decision log.
- Connectors: **Figma** (library, variables, file structure, comments) and/or **GitHub** (token files, component code, PR diff, comments). If the connector for the source of truth is missing, say "Missing connector: <name>. Cannot read the rules", and lint only against whatever source is connected, saying which one.

## Method

1. **Check connectors** and read `references/source-of-truth.md`.
   - If it names Figma: rules come from the Figma library.
   - If it names the repo: rules come from the repo.
   - If both exist: follow the named one, and **flag any mismatch** between them as a separate finding.
   - If it is empty: use whichever source is connected (Figma first), and tell the designer "Missing reference: source-of-truth.md".
2. **Load the rules:**
   - Figma: published variables (collections, modes, scopes), components and variants, styles, usage notes, naming conventions.
   - Repo: token files, component APIs, lint configs, contribution and naming rules, Storybook docs.
   - **Usage rules per component:** "when to use" and "when not to use", allowed variant and property combinations, nesting rules, content limits and how many may appear per view, from the component's description, documentation page or Storybook docs.
3. **Scan the target:**
   - Figma: traverse frames; for each node check instance status, bound variables, styles, spacing values, naming.
   - Code: scan the diff for literals and non-library components; check imports.
   - **Component usage:** for each instance, compare its purpose in the screen (what it does there: navigates, submits, selects, shows status) and its settings with that component's usage rules. Flag the wrong component for the job, combinations or nesting the docs forbid, content beyond documented limits, and instances behind the published library version. Where a component has no usage documentation, report "usage not checkable: missing docs" as info for the Design System Designer, never a guessed rule.
4. **Match each violation to a fix:** the correct token (nearest semantic token by role, then by value) or the right component.
5. **Skip accepted exceptions** from the decision log (list them as "excepted").
6. **Rate severity:** blocking / warning / info (the same table as `ds-preflight`).
7. **Comment:** on the Figma node (or annotation fallback) and on the PR line, one comment per violation, grouped when systemic.
8. **Return** the lint report with counts and the comment links.

## Knowledge

### Rule categories

| Rule | Violation | Fix suggestion |
| --- | --- | --- |
| Detached instance | A library component was detached (now plain frames) | Re-insert the library instance with the matching variant and props |
| Local component | Component created in the file instead of the library | Replace with the library component, or log a library gap |
| Hardcoded colour | Fill, stroke or text colour not bound to a variable; hex or rgb literal in code | Semantic colour token for the role (for example `color.text.secondary`), checked in every mode |
| Hardcoded typography | Text not using a library text style; font literals in code | The text style or type token for the role |
| Off-scale spacing | Padding, gap or margin not on the spacing scale or not bound to a token | The nearest spacing token; if exactly between two, prefer the one matching proximity grouping |
| Hardcoded radius, border, elevation, opacity | Raw values | The matching token |
| Motion literals | Duration and easing values in code or prototypes | Motion tokens |
| Primitive token used directly | `color.blue.500` used in a screen | The semantic token that references it |
| Wrong token for the role | For example a border token used as text colour | The token whose name matches the role |
| Deprecated component or token | Still in use | Its replacement from the deprecation notice |
| Naming | Layer, component or token names breaking conventions | The correct name pattern |
| Overrides | Library component props overridden outside allowed properties | Use an existing variant or property; or log a gap |
| Wrong component for the job | The component's purpose in the screen matches its documented "when not to use" (for example a button used for navigation where the docs require a link, or a modal where the docs require inline content) | The component the documentation recommends for that purpose |
| Disallowed combination | A variant and property combination the docs forbid, or more of a kind per view than allowed (for example two primary actions in one view) | The allowed combination |
| Disallowed nesting | A component placed inside another where the docs don't allow it | The documented composition or pattern |
| Content limits | Text beyond the documented length, or required content missing (for example an icon-only control without an accessible name) | Shorten it (UX Writer) or use the documented variant |
| Outdated instance | Instance from an older library version, or library updates not accepted | Accept the library update; check for breaking changes in the changelog |

### Choosing the right token for each violation

1. Determine the **role** of the value (text, surface, border, icon, focus; inset, stack, inline spacing).
2. Filter tokens by role (scope or naming).
3. Pick the token whose value matches in the current mode; if none matches exactly, pick the nearest and note the visual change.
4. Never suggest a primitive token in a screen.
5. If no token fits the role at all, it's a **token gap**: refer to `token-architecture`.

### Detecting detached instances and hardcoded values in Figma

- Frames named like library components but not instances → likely detached.
- Nodes with fills or strokes that have no bound variable and no style.
- Auto layout padding or item spacing values not matching any spacing variable, or not bound.
- Text nodes without a text style, or with overrides of font size or weight.

### Checking component usage

1. Name the instance's **job** in the screen from its context: navigate, submit, toggle, select one, select many, show status, show feedback, group content, disclose content.
2. Read the component's **usage rules** ("when to use", "when not to use", limits). Rules come only from the library's documentation; never judge usage from taste.
3. If the job matches "when not to use", find the component the docs recommend for that job and name it as the fix.
4. Check the settings: variant and property combinations, count per view, nesting, content length.
5. If usage problems repeat across files for the same component, report them as a **systemic usage issue**: the documentation or the component's API may need work (for `component-design` or `ds-governance`).

### Comment format

`[DS lint · <severity>] <rule>: found <value>, use <token or component>. Rule source: <Figma library | repo path>.`

## Output

**Lint report:**
```
Source of truth: <Figma library | repo> (mismatches flagged: n)
Result: PASS | PASS WITH WARNINGS | FAIL
Blocking: n · Warnings: n · Info: n · Excepted: n
Violations: [severity · rule · location link · found · fix (token/component)]
Component usage: [instance · location · job in the screen · problem · documented fix]
Systemic issues: [rule · count · where]
Usage not checkable (missing docs): [component]
Token gaps: [role · where needed]
Library gaps: [need · where]
Figma ↔ repo mismatches: [item · Figma value · repo value]
Comments posted: [links]
```

## Quality checklist

- [ ] Rules come only from the source of truth, never invented.
- [ ] Every violation names a specific fix.
- [ ] Every component instance was checked against its documented usage, or listed as "usage not checkable".
- [ ] Primitives are never suggested in screens.
- [ ] Accepted exceptions are respected.
- [ ] Mismatches between Figma and the repo are flagged when both exist.
- [ ] Comments are posted, or a fallback was used and named.

## References

Read from `references/`:
- `source-of-truth.md`: **which source the team follows** (Figma library or GitHub repo), with links. Required.
- `lint-rules.md`: extra team rules, severities, and allowed overrides.
- `naming-conventions.md`: layer, component and token naming.
- `exceptions.md`: standing exceptions approved by the library owners.
- `usage-guidelines.md`: links to each component's usage documentation, if it lives outside the library or Storybook.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
