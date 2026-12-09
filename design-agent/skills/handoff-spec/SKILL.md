---
name: handoff-spec
description: Use when a design is being handed off to engineering. Writes the dev spec (layout, tokens, component props, states, breakpoints, motion), acceptance criteria as Given/When/Then and redlines using token names, and attaches it to the Jira ticket as a draft that the designer then approves. Used by the UI Designer (Deliver, before the Approved for Dev gate).
user-invocable: false
metadata:
  version: "1.0.0"
---

# Handoff spec

## Purpose

Give engineers everything they need to build the design exactly as intended, without guessing, expressed in the design system's own language: components, props and tokens.

## When to use

At the start of Deliver, with no gate before it: "hand off", "write the dev spec", "acceptance criteria". The spec is what the designer reviews at the Approved for Dev gate, which the Design Lead asks after this skill returns.

## Inputs

- Final Figma links (screens, states, breakpoints); UX spec (states, roles, edge cases, events); copy deck; locale notes; validation report and accessibility requirements.
- The Jira epic or task.
- Connectors: **Figma** (design context, variables, Code Connect), **Jira** (attach spec, create sub-tasks). If one is missing, say "Missing connector: <name>" and return the spec as a document to attach by hand.

## Method

1. **Check connectors.** Don't wait for Approved for Dev: write the spec and mark it **Draft: awaiting Approved for Dev** until the Design Lead logs the approval.
2. **Read the design context** for each frame (layout, components, variables, Code Connect snippets).
3. **Layout:** grid, containers, spacing (token names), alignment, responsive behaviour per breakpoint.
4. **Components:** for each instance, the code component, props and variant (via Code Connect), slot content.
5. **Tokens:** colour, type, spacing, radius, elevation, motion, by token name only (never raw values).
6. **States:** every state from the spec with its trigger and visual.
7. **Breakpoints:** what changes at each (reflow, hide, collapse, reorder).
8. **Motion:** trigger, property, duration token, easing token, reduced-motion alternative.
9. **Accessibility:** focus order, ARIA pattern, accessible names, live regions, target sizes, from the audit.
10. **Analytics:** events and properties from the spec.
11. **Acceptance criteria** as Given/When/Then for each story and state.
12. **Redlines** only where a value isn't already obvious from components and tokens.
13. **Attach** the draft to the Jira ticket and link the Figma frames and the Notion page. List the proposed sub-tasks per screen or component in the spec; the Design Lead creates them only after Approved for Dev.

## Knowledge

### What a dev spec covers

| Area | Contents |
| --- | --- |
| Layout | Grid (columns, gutter, margin tokens), container widths, spacing tokens between sections, alignment, scroll areas, sticky elements |
| Tokens | Semantic token names for every colour, type style, spacing, radius, border, elevation, opacity, motion |
| Props | Component name, variant, size, boolean props, slots, icon names, from Code Connect |
| States | Default, hover, focus, active, disabled, loading, empty, error, success, offline, partial, read-only |
| Breakpoints | Behaviour at each breakpoint token (reflow, stacking, hide/show, truncation, line clamps) |
| Motion | Trigger → property → duration token → easing token → delay; reduced-motion alternative |
| Content | Copy deck keys, max lengths, truncation rules, plural formats |
| Accessibility | Focus order, ARIA pattern, names and descriptions, announcements, target sizes |
| Data and analytics | Data each element shows, formatting, events fired |
| Edge cases | From the spec's checklist, with the expected behaviour |

### Acceptance criteria (Given/When/Then)

```
Scenario: Email field shows an error when the format is invalid
  Given I am on the sign-up form
  When I enter "name@" in the Email field and move focus away
  Then the Email field shows its error state
  And the helper text reads "Enter an email address like name@example.com"
  And screen readers announce the error
  And the "Create account" button stays enabled
```

Rules: one behaviour per scenario; observable outcomes; include accessibility and analytics outcomes; cover the happy path, every state and the key edge cases; no implementation detail.

### Redline conventions

- Prefer component and token annotations over pixel redlines; redline only custom spacing between components, which must still be a spacing token.
- Use the team's annotation kit (from the library) for spacing, sizing, focus order and reading order.
- Annotate in a separate "Spec" section or page; never alter the design frames.
- Label token names, not values: `space.stack.lg`, not `24px`.
- Number focus order and reading order on a copy of each screen.

## Output

A dev spec attached to the Jira ticket and linked from the Deliver section of the Notion page, marked Draft until Approved for Dev:
1. Overview and links (Figma, Notion, prototype).
2. Per screen: layout, components and props, tokens, states, breakpoints, motion, accessibility, analytics, edge cases.
3. Acceptance criteria (Given/When/Then).
4. Annotated frames (focus order, redlines).
5. Open questions for engineering.

## Quality checklist

- [ ] The spec is marked Draft: awaiting Approved for Dev (the Design Lead marks it Approved after the gate).
- [ ] Every value is a token name; no raw values.
- [ ] Every component has its code name and props.
- [ ] Every state and breakpoint is specified.
- [ ] Acceptance criteria cover states, accessibility and analytics.
- [ ] The spec is attached to the ticket and linked from Notion.

## References

Read from `references/`:
- `handoff-template.md`: the team's spec template and Jira conventions.
- `annotation-kit.md`: link to the Figma annotation components.
- `definition-of-ready.md`: what engineering needs before starting.
- `breakpoints.md`: breakpoint tokens and the devices they cover.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
