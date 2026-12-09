---
name: ds-first-composition
description: Use when screens need to be designed. Composes first-draft screens in Figma only from the team's design system library components and tokens, on the grid and spacing scale, and flags missing components instead of drawing one-offs. Used by the UI Designer (Design).
user-invocable: false
metadata:
  version: "1.0.0"
---

# Design-system-first composition

## Purpose

Produce first-draft screens that are on-system from the first frame: every element is a library component instance, every value is a token, everything sits on the grid. Gaps in the library are surfaced, never patched.

## When to use

- Any request to design or mock up screens, flows or states.
- Fix loops after validation findings.
- Turning a spec's state inventory into screens.

## Inputs

- Spec (screens, states, roles, edge cases), flows, IA, copy (if ready).
- Brief slice: users, constraints, platforms, locales.
- The target Figma file or page (or create a new one).
- Connectors: **Figma** is required (library search, variables, write access). If it is missing, say "Missing connector: Figma" and return a component-by-component screen specification (component, variant, props, tokens) instead of drawing.

## Method

1. **Check connectors.** Before writing to Figma, load the Figma connector's own required skills (for example its "use" and "generate design" skills) and follow them.
2. **Load the library:** search the design system for the components, variants and variables (tokens) you need. Read usage notes and Code Connect mappings when available.
3. **Map the spec to components:** for each screen region, choose a component with the decision guide below. Record the mapping in a table.
4. **Find gaps:** a need no component covers. Try composition of existing components first; if that fails, log it under "Library gaps" (need, closest component, why it doesn't fit, proposed API). Never draw it.
5. **Set up frames** at the breakpoints in scope, using the grid tokens (columns, gutters, margins).
6. **Compose with auto layout**, spacing from the spacing scale only, colours, type, radius, elevation and motion from variables only.
7. **Build every state** from the spec (ideal, empty, loading, partial, error, offline, success) as separate frames, named `Screen / State / Breakpoint`.
8. **Use real-looking content** (from copy or synthetic data), including long strings. Never lorem ipsum in final frames.
9. **Self-check:** no detached instances, no raw hex values, no off-scale spacing, no local styles, every text style is a library style.
10. **Return** the Figma links, the component mapping table and the library gaps.

## Knowledge

### Component inventory and when to use each (general patterns)

| Need | Typical component | Use when | Not when |
| --- | --- | --- | --- |
| Primary action | Button (primary) | One main action per view | More than one primary on a screen |
| Secondary actions | Button (secondary / tertiary / link) | Alternatives, cancel | Navigation between pages (use a link) |
| Single choice, few options | Radio group / segmented control | 2–5 visible options | Many options (use select) |
| Single choice, many options | Select / combobox | More than 5 options; combobox if searchable | Few options (radio is faster) |
| Multiple choice | Checkbox group | Independent options | Instant settings (use a switch) |
| Instant on/off setting | Switch | The effect applies immediately | The form needs a submit |
| Short text input | Text field | Single-line values | Long text (textarea) |
| Feedback after an action | Toast / snackbar | Brief, non-blocking confirmation | Errors needing action (inline or banner) |
| Persistent page message | Banner / alert | System status, warnings | Field errors (inline) |
| Blocking decision | Dialog / modal | Confirm destructive or irreversible actions | Long forms or browsing |
| Secondary task on the same context | Sheet / drawer | Details or filters without leaving | Primary flows |
| Group related content | Card | Scannable, independent items | Everything (card soup) |
| Many items, compare attributes | Table / data grid | Comparing across columns | Small screens without a responsive pattern |
| Many items, scan and act | List | Uniform items | Rich comparison |
| Navigation between peer sections | Tabs | 2–5 views of the same object | Sequential steps (stepper) |
| Sequential steps | Stepper / progress | Multi-step tasks | Free navigation |
| Waiting | Skeleton / spinner / progress | Skeleton for layout loading; progress for known duration | Very short waits under about 300 ms |

The team's actual inventory comes from the library and `references/`; this table guides the choice.

### Token taxonomy

- **Primitive** (raw values: `color.blue.500`, `space.4`), never used directly in screens.
- **Semantic** (purpose: `color.text.primary`, `color.surface.default`, `color.border.critical`, `space.inset.md`), used in screens.
- **Component** (component-scoped: `button.primary.background`), used inside components.
Categories: colour, typography, spacing, sizing, radius, border width, elevation and shadow, opacity, motion (duration, easing), z-index, breakpoints, grid.

### Grids and spacing

- Spacing scale, usually based on 4 or 8 (for example 0, 2, 4, 8, 12, 16, 24, 32, 40, 48, 64). Off-scale values are violations.
- Layout grids per breakpoint: columns, gutter and margin from tokens.
- Proximity: tighter spacing inside a group than between groups.
- Touch targets: at least 24×24 px (WCAG 2.2 AA), 44×44 px recommended.

### Composition patterns

- One primary action per view; place it consistently.
- Visual hierarchy through size, weight, colour and spacing tokens, not one-off styles.
- Progressive disclosure for advanced options.
- Consistent page templates (header, content, actions) from the library when available.
- Responsive behaviour: reflow, don't shrink; define what stacks, hides or collapses.

### Reuse vs proposing a new component

1. Does an existing component (any variant) meet the need? → Use it.
2. Can existing components be composed to meet it? → Compose; document the pattern.
3. Is the need a one-off for this screen? → Rethink the design to use existing parts.
4. Is it a repeated need across products? → Log a library gap with need, use cases, proposed API and states. Never build it locally in the design file. The Design Lead sends it to the Design System Designer, which decides how to close it with `component-design` (closest existing component, extension, new component or backlog), and you swap in what it decided.

### Figma connector workflow

1. Create or open a session on the target file, as the connector requires.
2. Search the design system for components and variables.
3. Import component instances and bind variables, never raw values.
4. Build section by section with auto layout; screenshot to verify.
5. Read back metadata to check for detached instances and unbound values.

## Output

- **Figma screens:** one frame per screen × state × breakpoint, named consistently, built from library instances and variables only (links).
- **Component mapping table:** screen region → component → variant → props → tokens.
- **Library gaps:** need, closest component, why it doesn't fit, proposed API.
- **Self-check result:** detached instances 0, raw values 0, off-scale spacing 0 (or the list of exceptions).

## Quality checklist

- [ ] Every element is a library instance; none detached.
- [ ] Every colour, type style, spacing, radius and effect is a variable or library style.
- [ ] Spacing is on the scale; frames use grid tokens.
- [ ] All spec states exist for each screen.
- [ ] Gaps are logged, not drawn.
- [ ] Touch targets meet minimum sizes.

## References

Read from `references/`:
- `design-system.md`: links to the Figma library and repo, the component inventory and usage guidelines (overrides the general table).
- `tokens.md`: the token naming and tiers.
- `page-templates.md`: the team's page templates and layout rules.
- `platform-guidelines.md`: platform conventions the product follows.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
