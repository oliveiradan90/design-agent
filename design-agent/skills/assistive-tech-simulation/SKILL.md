---
name: assistive-tech-simulation
description: Use when a prototype or build must be checked with keyboard-only and screen-reader walkthroughs. Drives a headless browser with Playwright, reads the accessibility tree, simulates how VoiceOver and TalkBack would announce each step, and returns a walkthrough log with DOM fixes. Used by the Design Engineer (Validate).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Assistive technology simulation

## Purpose

Experience the interface the way keyboard and screen-reader users do, step by step, and fix the DOM so it announces and behaves correctly. Simulation catches most structural problems; it does not replace testing with disabled people.

## When to use

- After `accessibility-audit`, on a coded prototype or build (it needs a real DOM).
- "Can this be used with a screen reader / keyboard only?".
- Re-checks after accessibility fixes.

Not useful on static Figma files. For Figma Make prototypes, results are limited; say so.

## Inputs

- The prototype or build URL; tasks (from the usability test plan or the core flows).
- Accessibility audit issues (to verify).
- Connectors: a **browser automation tool** (the Playwright connector) is required. If missing, say "Missing connector: browser automation (Playwright). Walkthroughs not run" and return a manual walkthrough script the team can follow with real assistive technology.

## Method

1. **Check connectors.**
2. **Set up the browser:** headless, desktop and mobile viewports; reduced motion on; zoom at 100% and 200%.
3. **Keyboard-only walkthrough** for each task:
   - Start at the top of the page; use only Tab, Shift+Tab, Enter, Space, the arrow keys and Escape.
   - At each step, log: key pressed, focused element (role, name), whether focus is visible, whether it is obscured, what happened.
   - Check for traps, skipped elements, unreachable controls, focus loss after dynamic changes, illogical order.
4. **Read the accessibility tree** at each key state (page load, dialog open, error shown, success): use the browser tool's accessibility snapshot. Log each interactive node's role, name, value and states.
5. **Screen-reader walkthrough (simulated):** traverse the tree in reading order and write what would be announced: "<name>, <role>, <state>". Check headings outline, landmarks, form labels and descriptions, live-region announcements for status and errors, and image alternatives.
6. **Platform notes:** add VoiceOver (iOS/macOS) and TalkBack (Android) specific behaviours that would differ (see Knowledge).
7. **Find the root cause** of each problem in the DOM: wrong element, missing name, wrong order, missing live region, focus not managed.
8. **Write DOM fixes:** the smallest change, preferring native elements over ARIA, and design system component props over custom code.
9. **Re-run** the walkthrough on fixed builds when available.
10. **Return** the walkthrough log and fixes, with the WCAG criterion each relates to.

## Knowledge

### Driving a headless browser with Playwright

- Navigate, set the viewport, emulate reduced motion and colour schemes.
- Keyboard: press Tab, Shift+Tab, Enter, Space, the arrow keys and Escape; read the focused element after each press.
- Accessibility snapshot: the computed accessibility tree (role, name, value, states, children). It is what assistive technology consumes.
- Locate by role and accessible name (the way users find things), not by CSS selectors.
- Screenshot each focused state to check the visible focus indicator.
- Run an automated rules engine (for example axe-core) inside the page for a baseline.

### Keyboard-only expectations

- Every interactive element is reachable and operable; the order follows the visual order.
- Tab moves between components; arrow keys move within composite widgets (tabs, menus, radio groups, grids).
- Enter activates links and buttons; Space activates buttons, checkboxes and switches.
- Escape closes dialogs, menus and popovers, and returns focus to the trigger.
- A skip link to the main content is the first focusable element on content-heavy pages.

### Reading the accessibility tree

- **Name:** from content, `<label>`, `aria-labelledby`, `aria-label` (in that order of preference); must match the visible label (WCAG 2.5.3).
- **Role:** native element or ARIA role; must match behaviour.
- **States:** expanded, selected, checked, pressed, disabled, invalid, current.
- **Description:** helper and error text via `aria-describedby`.
- Red flags: generic or empty names ("button", "image"), roles that don't match behaviour (clickable `div`), duplicate landmarks with no labels, headings that skip levels, hidden content still in the tree or visible content missing from it.

### VoiceOver and TalkBack behaviour

| Topic | VoiceOver (iOS) | TalkBack (Android) |
| --- | --- | --- |
| Navigation | Swipe right/left moves through elements; rotor for headings, links, form controls | Swipe right/left; reading controls menu for headings, links, controls |
| Activation | Double-tap | Double-tap |
| Announcement order | Name, role, state, hint | Name, state, role, usage hint |
| Live regions | Polite announcements can be delayed or dropped under heavy updates | Similar; test repeated updates |
| Custom gestures | Swipe gestures conflict with VoiceOver gestures; offer button alternatives | Same |
| Focus after changes | Focus may stay on removed elements; manage it explicitly | Same |

Desktop screen readers (VoiceOver on macOS, NVDA, JAWS) also use browse vs focus modes; composite widgets must handle arrow keys in focus mode.

### Fixing DOM order and common fixes

- Visual order from CSS (flex/grid `order`, absolute positioning) that differs from DOM order → change the DOM order, not `tabindex`.
- Never use positive `tabindex`; use `tabindex="0"` only for custom widgets and `-1` for programmatic focus targets.
- Clickable `div` → `<button>` or `<a href>`.
- Icon button without a name → visible label or `aria-label` matching the tooltip.
- Errors not announced → link with `aria-describedby`, set `aria-invalid`, announce a summary via a live region, move focus on submit.
- Dialog → native `<dialog>` or the design system's dialog component, with a focus trap and focus return.
- Dynamic status ("Saved") → `role="status"` region present in the DOM before the update.

## Output

1. **Walkthrough log** per task and mode (keyboard, simulated VoiceOver, simulated TalkBack): step, action, focused element (role, name, state), announcement, expected, result (OK / issue).
2. **Issues** with root cause, WCAG criterion, severity, affected users.
3. **DOM fixes:** before/after snippets, preferring native elements and design system props; library gaps when the component itself is at fault.
4. **Limits:** "Simulated walkthrough. Confirm with real assistive technology and users."

## Quality checklist

- [ ] Every core task walked keyboard-only and with a simulated screen reader.
- [ ] Accessibility tree captured at every key state.
- [ ] Each issue has a root cause and the smallest fix.
- [ ] No positive tabindex or unnecessary ARIA in fixes.
- [ ] Library-level issues are logged as gaps for the design system.
- [ ] Limits of simulation stated.

## References

Read from `references/`:
- `supported-at.md`: the assistive technology and browser combinations the team supports.
- `ds-accessibility.md`: ARIA patterns and keyboard behaviour of each design system component.
- `test-accounts.md`: credentials and entry points for prototypes and builds.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
