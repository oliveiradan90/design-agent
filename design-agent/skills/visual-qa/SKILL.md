---
name: visual-qa
description: Use on every PR that changes UI, to check the build matches the approved design. Runs visual regression (Playwright screenshots, Chromatic), applies diff thresholds across a breakpoint × browser matrix, detects hardcoded values, and files Jira tickets with side-by-side diffs. Used by the Design Engineer (Deliver).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Visual QA

## Purpose

Catch visual drift between the approved design and the build, on every PR, before it merges, and make each issue easy to fix with a side-by-side diff.

## When to use

- Every PR that touches UI in the initiative's scope.
- "QA the build against the designs".
- After design system updates that may cause regressions.

## Inputs

- The PR (branch, preview URL); approved Figma frames; the dev spec.
- Breakpoints and browsers in scope (from references).
- Connectors: **GitHub** (PR, diff, comments), a **browser automation tool** (screenshots), **Figma** (reference images), **Jira** (tickets). Optional: the team's visual regression service (for example Chromatic). If one is missing, say "Missing connector: <name>" and explain which part of the QA was skipped.

## Method

1. **Check connectors.**
2. **List the screens and states** changed by the PR (from the diff and the spec).
3. **Capture the build:** for each screen × state × breakpoint × browser in the matrix, take a screenshot of the preview with the browser tool (fixed data, animations disabled, fonts loaded).
4. **Get the references:** export the matching Figma frames at the same size, and the baseline screenshots from the main branch.
5. **Compare:**
   - **Design vs build:** side-by-side and overlay; check layout, spacing, type, colour, components, content, states.
   - **Regression:** build vs main-branch baseline, with diff thresholds.
6. **Detect hardcoded values** in the PR diff (see Knowledge).
7. **Classify** each difference: bug, intentional (spec changed; needs a decision log entry), acceptable rendering difference.
8. **Comment on the PR** with a summary table and the diffs.
9. **File Jira tickets** for bugs with the template below, linked to the PR and the epic or task.
10. **Return** the QA report: pass / fail per screen and the tickets.

## Knowledge

### Visual regression

- **Playwright screenshots:** deterministic setup (fixed viewport, device scale factor, locale, time zone, seeded data, animations and carets disabled, web fonts awaited); mask dynamic regions (dates, avatars); compare against stored baselines.
- **Chromatic (or similar):** snapshots each Storybook story across browsers and viewports, highlights changes, requires review to accept new baselines.
- Baselines update only when a change is intentional and reviewed.

### Diff thresholds (defaults; team values in references)

| Comparison | Threshold |
| --- | --- |
| Regression (build vs baseline) | Pixel ratio ≤ 0.1% and per-pixel colour tolerance ~0.1 (anti-aliasing); anything above → review |
| Design vs build, spacing | Must match the token; any off-token value is a bug |
| Design vs build, size and position | ±1 px rendering tolerance |
| Colour | Must equal the token value in the current mode |
| Typography | Same text style token (family, size, weight, line height) |

### Breakpoint × browser matrix (defaults)

| | Small (≈360–375) | Medium (≈768) | Large (≈1280) | Extra large (≈1440+) |
| --- | --- | --- | --- | --- |
| Chromium | ✓ | ✓ | ✓ | ✓ |
| WebKit (Safari) | ✓ | ✓ | ✓ | — |
| Firefox | — | — | ✓ | — |

Plus: dark mode / high contrast where supported; 200% zoom on one breakpoint; one RTL locale if in scope. The team's matrix comes from references.

### Detecting hardcoded values

Scan the PR diff for:
- Colour literals (`#hex`, `rgb(`, `hsl(`, named colours) outside the token package.
- Pixel or rem values for spacing, size, radius, font size, line height that are not token references.
- Font family strings, shadow and z-index literals, duration and easing literals.
- Inline styles that override library components; copied library component code.
For each: file, line, value, the matching token (from `ds-linting`), suggested change.

### Jira ticket template (visual bug)

```
Summary: [Visual] <Screen> / <State> / <Breakpoint>: <short description>
Type: Bug · Labels: design-agent, visual-qa · Links: PR, epic/task, Notion page
Description:
  Expected (design): <Figma frame link> + image
  Actual (build): <preview URL> + screenshot
  Side-by-side / overlay diff: <image>
  Difference: <what differs, with token names: expected space.stack.md, found 18px>
  Environment: <browser, viewport, mode, locale>
  Severity: blocker / major / minor / cosmetic
  Acceptance criteria: Given/When/Then from the spec
```

## Output

- **QA report** on every PR: table of screen × state × breakpoint × browser with pass / fail, diffs, and hardcoded values found.
- **PR comment** with the summary.
- **Jira tickets** with side-by-side diffs for each bug.
- In the chosen deliverable format, linked from the Notion page.

## Quality checklist

- [ ] Every changed screen and state was checked across the matrix.
- [ ] Screenshots are deterministic (data, fonts, animations).
- [ ] Every bug has a side-by-side diff and token names.
- [ ] Hardcoded values were scanned in the diff.
- [ ] Intentional changes are flagged for a decision-log entry, not silently accepted.
- [ ] Baselines were not updated without review.

## References

Read from `references/`:
- `browser-matrix.md`: the team's supported browsers, devices and breakpoints.
- `visual-regression.md`: tooling (Playwright config, Chromatic project), thresholds, baseline policy.
- `jira-bug-template.md`: the team's bug template and fields.
- `stack.md`: where styles and tokens live in the codebase (to scan for hardcoded values).

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
