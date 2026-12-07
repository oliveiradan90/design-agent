---
name: prd-to-spec
description: Use when a PRD, product request or agreed brief must become a UX spec that design and engineering can build from. Inventories every UI state, role and permission, micro-interaction, edge case and analytics event, so nothing is left undefined. Used by the UX Designer (Define).
user-invocable: false
metadata:
  version: "0.2.0"
---

# PRD to spec

## Purpose

Turn intent into a complete UX specification: every screen, every state, every role, every edge case and every analytics event defined before design starts, so designs are complete and engineering never has to guess.

## When to use

- "Turn this PRD into a spec", "what states do we need?", "list the edge cases".
- After the brief and flows, before Design.
- When a design review reveals missing states.

## Inputs

- PRD or request; the brief; flows and IA.
- Existing screens or components affected.
- Connectors: **Notion** (PRD and brief). Optional: **Jira** (linked tickets), **Figma** (existing screens), **analytics** (existing event names). If one is missing, say "Missing connector: <name>".

## Method

1. **Check connectors** and read the PRD, brief and flows.
2. **List screens and components** in scope, from the flows.
3. **For each screen, fill the state inventory**: all seven states.
4. **Define roles and permissions**: who sees, edits, approves or deletes; what the UI shows when an action isn't allowed.
5. **Specify micro-interactions** for each interactive element.
6. **Run the edge-case checklist** for each screen.
7. **Define analytics events** with the naming convention.
8. **Write functional requirements** as user stories with acceptance criteria (Given/When/Then).
9. **List open questions** for product and engineering.
10. **Return** the spec and the decisions needed.

## Knowledge

### UI state inventory

| State | Definition | Must specify |
| --- | --- | --- |
| Ideal | Normal state with typical data | Layout, content, actions |
| Empty | No data yet (first use, cleared, no results) | Why it's empty, what to do next, primary action; different for first use vs no results |
| Loading | Waiting for data or an action | Skeleton vs spinner; what stays interactive; timeout behaviour |
| Partial | Some data present or some parts failed | What shows, what's missing, how to complete |
| Error | Something failed | What happened, why, how to recover; field-level vs page-level; retry |
| Offline | No connection | What still works, queued actions, reconnection |
| Success | Action completed | Confirmation, next step, undo if possible |

Also consider: disabled, read-only, first-time vs returning, overflow (too much data), stale data.

### Roles and permissions

Matrix: rows = actions (view, create, edit, delete, approve, export, share); columns = roles; cells = allowed / not allowed / conditional (with condition). For each "not allowed": hide, disable with explanation, or show and explain on attempt. Choose consistently, and explain the choice.

### Micro-interactions

For each: **trigger** (user or system) → **rules** (what happens) → **feedback** (what the user sees, hears or feels) → **loops and modes** (repeat, change over time). Use the design system's motion tokens for duration and easing; respect reduced-motion settings.

### Edge-case checklist

Data: zero, one, many, maximum; very long text; special characters, emoji, right-to-left text; missing optional fields; duplicates; stale data; concurrent edits.
Input: invalid formats; paste; autofill; very fast repeated actions (double submit).
System: slow network; timeout; server error; partial failure; rate limits; session expiry.
Context: small and large viewports; zoom to 200% and 400%; landscape; keyboard-only; screen reader; dark mode or high contrast; locales (number, date, currency formats).
User: first-time; returning; interrupted and resuming; lacks permission; account in an unusual status.
Lifecycle: deleting something referenced elsewhere; undo; irreversible actions (need confirmation).

### Analytics event naming

- Format: `object_action` in snake_case, past tense: `form_submitted`, `filter_applied`, `onboarding_step_completed`.
- One event per meaningful user action or system outcome, not per click.
- Properties carry the detail: `{ step: 2, method: "manual", error_type: "validation" }`.
- No personal data in event names or properties.
- Each event maps to a metric in the brief. An event with no metric is questioned.
- Event table: name, trigger, properties (name, type, example), metric it supports, owner.

## Output

A UX spec:
1. **Scope:** screens and components.
2. **State inventory:** for each screen, a table of the seven states (plus the extras that apply).
3. **Roles and permissions** matrix.
4. **Micro-interactions** table.
5. **Edge cases**, per screen, with the expected behaviour.
6. **Analytics events** table.
7. **User stories with acceptance criteria** (Given/When/Then).
8. **Open questions** with owner.

## Quality checklist

- [ ] Every screen has all seven states specified, or marked N/A with a reason.
- [ ] Every "not allowed" permission has defined UI behaviour.
- [ ] The edge-case checklist was run for each screen.
- [ ] Every event follows the naming convention and maps to a metric.
- [ ] No personal data in analytics.
- [ ] Acceptance criteria are testable.

## References

Read from `references/`:
- `analytics-conventions.md`: the team's event naming, required properties and tracking plan.
- `roles.md`: the product's roles and permission model.
- `spec-template.md`: the team's spec template.
- `domain-edge-cases.md`: edge cases specific to the product's domain or regulation.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
