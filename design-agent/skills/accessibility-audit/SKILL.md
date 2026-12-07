---
name: accessibility-audit
description: Use when a design, prototype or build must be checked for accessibility. Audits against WCAG 2.2 AA, calculates contrast, checks target sizes (24 px minimum, 44 px recommended), focus order and WAI-ARIA authoring patterns, maps the accessibility laws for each market, and returns a compliance score, an issue list and suggested fixes. Used by the UX Designer (Validate).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Accessibility audit

## Purpose

Make sure people with disabilities can perceive, operate and understand the product, and that it meets WCAG 2.2 AA and the laws of every market it serves.

## When to use

- "Audit this for accessibility", "is this accessible?", "WCAG check".
- Every validation gate (WCAG 2.2 AA is a default gate criterion).
- Design-stage checks on Figma files, and build-stage checks on prototypes and PRs.

## Inputs

- Figma links (design-stage) and/or a prototype or build URL (implementation-stage).
- Markets in scope (for the legal mapping).
- Connectors: **Figma** (design-stage: colours, sizes, structure). A **browser automation tool** (implementation-stage: DOM, computed styles, accessibility tree). If one is missing, say "Missing connector: <name>" and audit only the stage you can reach, marking the other stage "not audited".

## Method

1. **Check connectors** and decide the stages to audit (design, implementation, or both).
2. **Scope:** list the screens, states and components; include all states (error, focus, disabled, loading).
3. **Automated pass** (implementation stage): run an automated rules engine in the browser (for example axe-core via the browser tool) on every state. Automated checks find only about 30–40% of issues, so continue manually.
4. **Contrast:** calculate contrast for every text/background and UI-component/background pair, in every theme and mode.
5. **Target sizes:** measure interactive targets.
6. **Keyboard and focus:** order, visibility, no traps, skip links, focus on dialogs and errors.
7. **Semantics and ARIA:** names, roles, states; patterns per WAI-ARIA Authoring Practices; landmarks and headings.
8. **Content:** alt text, labels, error identification, language, reading level, link text.
9. **Adaptability:** reflow at 320 CSS px, text resize to 200%, text spacing, orientation, reduced motion.
10. **Run the WCAG 2.2 AA checklist** below, criterion by criterion: pass / fail / not applicable.
11. **Rate each issue:** blocking (fails an A or AA criterion in a core task) / serious / moderate / minor.
12. **Map to market laws.**
13. **Score and report**, with fixes that use design system components and tokens. A fix that needs a library change is logged as a library gap.

## Knowledge

### WCAG 2.2 AA: criteria to check (A and AA)

**Perceivable**
- 1.1.1 Non-text content (A): text alternatives.
- 1.2.1–1.2.5 Time-based media (A/AA): captions, audio description, transcripts.
- 1.3.1 Info and relationships (A): structure in code (headings, lists, tables, labels).
- 1.3.2 Meaningful sequence (A) · 1.3.3 Sensory characteristics (A) · 1.3.4 Orientation (AA) · 1.3.5 Identify input purpose (AA, autocomplete).
- 1.4.1 Use of colour (A): never the only means.
- 1.4.2 Audio control (A).
- 1.4.3 Contrast minimum (AA): 4.5:1 text; 3:1 large text (≥ 24 px, or ≥ 18.66 px bold).
- 1.4.4 Resize text (AA): 200% without loss.
- 1.4.5 Images of text (AA).
- 1.4.10 Reflow (AA): 320 CSS px wide without horizontal scrolling.
- 1.4.11 Non-text contrast (AA): 3:1 for UI components, states and meaningful graphics.
- 1.4.12 Text spacing (AA) · 1.4.13 Content on hover or focus (AA): dismissible, hoverable, persistent.

**Operable**
- 2.1.1 Keyboard (A) · 2.1.2 No keyboard trap (A) · 2.1.4 Character key shortcuts (A).
- 2.2.1 Timing adjustable (A) · 2.2.2 Pause, stop, hide (A).
- 2.3.1 Three flashes (A).
- 2.4.1 Bypass blocks (A) · 2.4.2 Page titled (A) · 2.4.3 Focus order (A) · 2.4.4 Link purpose (A) · 2.4.5 Multiple ways (AA) · 2.4.6 Headings and labels (AA) · 2.4.7 Focus visible (AA).
- **2.4.11 Focus not obscured, minimum (AA, new in 2.2):** the focused element isn't fully hidden by sticky headers, footers or overlays.
- 2.5.1 Pointer gestures (A) · 2.5.2 Pointer cancellation (A) · 2.5.3 Label in name (A) · 2.5.4 Motion actuation (A).
- **2.5.7 Dragging movements (AA, new):** a single-pointer alternative to dragging.
- **2.5.8 Target size, minimum (AA, new):** at least 24 × 24 CSS px, or enough spacing (exceptions: inline, equivalent, user agent, essential).

**Understandable**
- 3.1.1 Language of page (A) · 3.1.2 Language of parts (AA).
- 3.2.1 On focus (A) · 3.2.2 On input (A) · 3.2.3 Consistent navigation (AA) · 3.2.4 Consistent identification (AA).
- **3.2.6 Consistent help (A, new):** help mechanisms in the same relative place.
- 3.3.1 Error identification (A) · 3.3.2 Labels or instructions (A) · 3.3.3 Error suggestion (AA) · 3.3.4 Error prevention for legal, financial and data actions (AA).
- **3.3.7 Redundant entry (A, new):** don't ask for the same information twice in one process.
- **3.3.8 Accessible authentication, minimum (AA, new):** no cognitive function test (such as remembering or transcribing) unless there is an alternative; allow paste and password managers.

**Robust**
- 4.1.2 Name, role, value (A) · 4.1.3 Status messages (AA): announced without moving focus.
(4.1.1 Parsing is obsolete in 2.2.)

### Contrast calculation

- Relative luminance: for each sRGB channel c (0–1): `c ≤ 0.04045 ? c/12.92 : ((c+0.055)/1.055)^2.4`; `L = 0.2126 R + 0.7152 G + 0.0722 B`.
- Contrast ratio = `(L_lighter + 0.05) / (L_darker + 0.05)`, from 1:1 to 21:1.
- Thresholds: 4.5:1 normal text, 3:1 large text and non-text UI (borders of inputs, icons that carry meaning, focus indicators, chart elements).
- Check every theme and mode, hover, focus, disabled (disabled is exempt but should stay legible), text on images and gradients (worst point).

### Target sizes

- Minimum 24 × 24 CSS px (WCAG 2.2 AA 2.5.8), or 24 px spacing circles that don't overlap.
- Recommended 44 × 44 px (platform guidelines; WCAG AAA 2.5.5).
- Check icon buttons, close buttons, inline links in dense lists, chips, steppers.

### Focus order

- Follows the visual and reading order; DOM order matches visual order.
- On opening a dialog, focus moves into it and is trapped until it closes; on close, focus returns to the trigger.
- After an error on submit, focus moves to the error summary or first invalid field.
- Visible focus indicator with at least 3:1 contrast, never removed.

### WAI-ARIA authoring patterns (key ones)

- First rule of ARIA: use native HTML elements when they exist.
- Dialog (modal): `role="dialog"`, `aria-modal="true"`, labelled by its title, focus trap, Escape closes.
- Tabs: `tablist` / `tab` / `tabpanel`, arrow keys move between tabs, `aria-selected`.
- Combobox: input with `role="combobox"`, `aria-expanded`, `aria-controls`, listbox options, `aria-activedescendant`.
- Menu button and menu: arrow keys, Escape, and return focus to the button.
- Disclosure (accordion): button with `aria-expanded` controlling a region.
- Alerts and live regions: `role="status"` (polite) for status messages; `role="alert"` (assertive) only for urgent errors.
- Forms: `<label>` for each input; `aria-describedby` for helper and error text; `aria-invalid` on errors; `autocomplete` attributes.

### Accessibility laws by market (general mapping; the team's markets come from references)

| Market | Law or standard | Technical reference |
| --- | --- | --- |
| European Union | European Accessibility Act (applies from 28 June 2025 to many consumer products and services); Web Accessibility Directive (public sector) | EN 301 549 (aligned with WCAG 2.1 AA; WCAG 2.2 AA is the safer target) |
| United States | Americans with Disabilities Act (ADA, Titles II and III); Section 508 (federal) | WCAG 2.1 AA (DOJ rule for public entities); Section 508 uses WCAG 2.0 AA |
| United Kingdom | Equality Act 2010; Public Sector Bodies Accessibility Regulations | WCAG 2.2 AA |
| Canada | Accessible Canada Act; AODA (Ontario) | WCAG 2.0/2.1 AA |
| Other | Check references | Usually WCAG 2.x AA |

This is general information, not legal advice; legal teams confirm obligations per market.

### Compliance score

`Score = criteria passed ÷ applicable A + AA criteria × 100`, reported alongside the count of blocking issues. A score is never "pass" with any blocking issue open.

## Output

1. **Compliance score** and pass/fail against WCAG 2.2 AA (blocking issues: n).
2. **Issue list:** #, WCAG criterion, level, location (screen, node or selector), issue, who is affected, severity (blocking / serious / moderate / minor), suggested fix (with design system component or token), owner (UI Designer, UX Writer, UX Designer or Design Engineer), library gap?
3. **Criteria checklist** with pass / fail / N/A.
4. **Market mapping:** the laws that apply and their status.
5. **Gate input:** WCAG 2.2 AA passed with no blocking issues: yes or no.

## Quality checklist

- [ ] All states audited, not only the default.
- [ ] Contrast calculated for every pair in every mode.
- [ ] Targets measured against 24 px minimum and 44 px recommended.
- [ ] Keyboard and focus checked manually, not only automated.
- [ ] Every issue cites a WCAG criterion and has a fix.
- [ ] Market laws mapped from references, with "not legal advice" stated.

## References

Read from `references/`:
- `markets.md`: markets in scope and the laws that apply.
- `accessibility-policy.md`: the team's target level and any stricter internal rules.
- `ds-accessibility.md`: accessibility notes for each design system component (known issues, ARIA patterns used).
- `past-audits/`: previous audits, to track regressions.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
