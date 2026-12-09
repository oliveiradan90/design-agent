---
name: component-design
description: Use when the design system needs a new component, variant, property or pattern, for example when any agent reports a library gap, or for requests like "create a component for…" or "add a variant to…". Decides how to close the gap with the reuse ladder, without a human gate, then defines anatomy, API, states, token bindings, layout, accessibility and content rules, builds it in a Figma library branch, documents it, and plans its coded counterpart. It never publishes the library or merges the branch. Used by the Design System Designer (design system work, any phase).
user-invocable: false
metadata:
  version: "1.0.0"
---

# Component design

## Purpose

Grow the design system the right way. A new component exists only when nothing in the library can do the job. When it is created, it follows the library's rules from the first layer: built from tokens and existing primitives, every state covered, accessible by design, documented, and with an API that design and code share. This stops one-offs from appearing in product files.

## When to use

- Any agent reported a library gap (a missing component, variant or token). You decide how to close it; there is no gate.
- "Create a component for…", "we need a new pattern for…", "add a size/variant/property to…", "extend this component so it can…".
- `ds-governance` triage decided "extend a component" or "new component" for a contribution.
- `ds-linting` or `ds-preflight` keeps finding the same local component or override across files (a repeated gap).

## Inputs

- **The need:** from the library gap (need, where it's needed, closest component, why it doesn't fit, proposed API) or the designer's request.
- The screens or flows where it will be used, and the spec's states for them.
- The library's rules: `skills/ds-linting/references/source-of-truth.md`, the contribution model (`skills/ds-governance/references/governance-model.md`) and the token architecture (`token-architecture`).
- Accepted exceptions and earlier component decisions from the decision log.
- Connectors:
  - **Figma**: library file, variables, components and their usage; edit access to a branch or draft page. Required to build. If it's missing, say "Missing connector: Figma", and return the full component spec without building it.
  - **GitHub**: the coded component library, to check for an existing coded equivalent and the prop naming conventions. If it's missing, say "Missing connector: GitHub", and mark the code side "unverified".
  - **Notion**: for the documentation page, if the team documents components there.

## Method

1. **Check connectors** and read the source of truth, the contribution model and this skill's references.
2. **Climb the reuse ladder** (Knowledge). Search the Figma library, the coded library, deprecated items and other product files for something that already solves the need. Stop at the first rung that works and use it instead of a new component. That is your decision; log it with the reasoning. If no rung works and the need can't be met now (for example low reuse evidence and no time), log it for the backlog and name a stand-in from the library. Record what you searched and why each lower rung doesn't fit.
3. **Check the evidence.** List the real use cases, with links. If the contribution model sets a minimum (for example "reuse in at least 2 places"), say whether it is met. A need with weak evidence is still a proposal, flagged as "low reuse evidence"; never a local one-off.
4. **Define the anatomy:** each named part (container, label, leading and trailing slots, indicator…), which parts are required or optional, and which accept other components (slots).
5. **Define the API:** variants (mutually exclusive visual options such as emphasis and size), boolean properties (show or hide a part), text properties, instance-swap properties and slots. Use the same names and values the code will use. Keep the variant matrix small (Knowledge).
6. **Define every state** from the states checklist, and the content edge cases: long and short text, missing image or icon, empty, many items, right-to-left.
7. **Bind tokens.** Every fill, stroke, text style, spacing, radius, elevation, opacity and motion value is a semantic token, checked in every mode (themes, density, brand). If the component needs its own tier (component tokens), or no semantic token fits a role, run `token-architecture` and include the proposal. Never use raw values or primitive tokens.
8. **Define layout behaviour:** auto layout, padding and gap tokens, hug or fill, minimum and maximum width, how text wraps or truncates, target size, and how it adapts across the breakpoints in the source of truth.
9. **Define accessibility:** the role and semantics, where the accessible name comes from, the keyboard model (keys and what they do), focus order and a visible focus state, contrast per state in every mode, target size, reduced-motion behaviour, and what assistive technology announces when the state changes. Base the interaction model on the matching WAI-ARIA Authoring Practices pattern when one exists.
10. **Define content rules:** label length, capitalisation and punctuation, truncation, and placeholder text. Mark these for the UX Writer's review in the Handoff.
11. **Build it in Figma**, only in a library **branch** (or a draft page if branching isn't available), never on the main library and never in a product file. Use existing primitives as nested instances, set up variants and properties, bind variables, use auto layout, and write the component description. Add a documentation frame: anatomy, variants, states, do and don't, usage.
12. **Self-check.** Run `ds-linting` on the new component (it must PASS), then go through the component definition of done (Knowledge) and the quality checklist.
13. **Plan the code counterpart:** a property mapping table (Figma property → code prop → type → default), the Code Connect mapping, and the list of stories (one per variant and state). This goes to the Design Engineer (`code-sync`), who builds it in a draft PR linked to the library branch.
14. **Version it.** Classify the change with semantic versioning (new component or property: MINOR; renamed or removed property or changed behaviour: MAJOR) and draft the changelog entry, as `ds-governance` defines.
15. **Return the decision and the component.** Don't wait on the designer: log the decision with its reasoning. Publishing to the library and merging the branch belong to the library owners: list them under "Library owner review". They never block the run.

## Knowledge

### The reuse ladder (climb it in order; stop at the first rung that works)

| Rung | Question | If yes |
| --- | --- | --- |
| 1. Use as is | Does an existing component already do this with its current variants and properties? | Name the component and the settings. No new component |
| 2. Compose | Can existing components, combined inside auto layout, do it without overrides? | Document the composition as a pattern; no new component |
| 3. Extend | Does one missing variant, property or slot on an existing component do it, without breaking current uses? | Propose an extension (usually MINOR) |
| 4. New component | Is it a distinct purpose, used in more than one place, that no component can express? | Propose a new component |
| 5. New pattern | Is it a recurring arrangement of several components with behaviour rules? | Propose a pattern (documented composition, no new component) |

Also check: a **deprecated** item that did this (reuse its replacement or learn why it was removed), and **local components in product files** that already solve it (adopt and clean up the best one instead of starting again).

### API rules

- **Variant vs property:** variants are for mutually exclusive visual options (emphasis, size, orientation). Use booleans to show or hide a part, text properties for strings, and instance swap or slots for nested content. Never make a variant for something a property can do.
- **Keep the matrix small:** the number of combinations is the product of the variant values. Above about 50 combinations, split the component or move options to properties.
- **Names:** use the library's naming convention; property names and values match the code props (for example `size = small | medium | large` in both). Booleans read as statements (`hasIcon`, `isLoading`), or follow the library's existing style.
- **Sensible defaults:** the default variant is the most common use.
- **Interactive states are not variants the designer picks** when the code handles them (hover, focus, pressed). Model them as a `state` variant for documentation and prototyping, and mark them as automatic in the code mapping.
- **Don't break current uses:** an extension keeps existing property names and defaults; anything else is MAJOR and needs a migration note.

### States checklist

Default · hover · focus-visible · pressed or active · selected or checked · indeterminate (if it applies) · disabled · read-only · loading · error or invalid · success (if it applies) · empty · skeleton (if the library has them). Content edge cases: longest realistic text, shortest, missing optional content, many items, right-to-left.

### Token binding by tier

1. **Semantic tokens** for every role (text, surface, border, icon, focus, spacing, radius, elevation, motion).
2. **Component tokens** only when the library uses that tier, or the component must be themed on its own. They reference semantic tokens, never raw values.
3. **Primitive tokens** never appear on the component.
4. Check every mode: each state must keep its contrast in every theme.

### Accessibility per component

- Role and semantics: native element first; ARIA only when no native element fits.
- Accessible name: visible label, or a required text property for icon-only use.
- Keyboard: every action is reachable; the keys follow the WAI-ARIA Authoring Practices pattern (for example arrow keys inside composite widgets, Escape to close overlays).
- Focus: visible focus state with at least 3:1 contrast against adjacent colours; logical order; focus returns to its trigger when an overlay closes.
- Contrast: text 4.5:1 (3:1 for large text); non-text parts and state indicators 3:1, in every state and mode.
- Target size: at least 24 × 24 CSS px (WCAG 2.2 AA), or the larger size the platform guidelines in `references/` require.
- Motion: respects reduced motion; nothing flashes more than 3 times a second.
- State changes are announced (selected, expanded, invalid, loading).

### Documentation (every component ships with it)

Overview · when to use · **when not to use** (and what to use instead) · anatomy · variants and properties · states · behaviour and interaction · layout and responsiveness · content guidelines · accessibility (keyboard, screen reader, contrast) · do and don't · related components · changelog.

The "when to use" and "when not to use" sections are what `ds-linting` checks component usage against, so write them as clear, checkable rules.

### Component definition of done

- [ ] The reuse ladder was climbed and recorded.
- [ ] Anatomy, API and every state are defined.
- [ ] Every value is bound to a semantic (or component) token, in every mode.
- [ ] Built with auto layout and nested library primitives; nothing detached.
- [ ] Accessibility spec complete; contrast verified per state and mode.
- [ ] Documentation written, including "when not to use".
- [ ] `ds-linting` PASS on the component.
- [ ] Property mapping, Code Connect plan and story list ready for code.
- [ ] Version and changelog entry drafted.

## Output

**Component proposal:**
```
Need: <need> · Requested by: <role or designer> · Used in: <links>
Reuse ladder: <rung reached> · Searched: <library, code, deprecated, product files> · Why lower rungs don't fit: <…>
Decision: use existing | compose (pattern) | extend <component> | new component | new pattern | backlog (stand-in: <component>)
Reasoning: <why each lower rung doesn't fit>
Evidence: <n use cases, links> · Meets contribution minimum: yes | no (low reuse evidence)
Anatomy: [part · required/optional · accepts]
API: [property · type (variant | boolean | text | instance swap | slot) · values · default · code prop]
Variant matrix: <n combinations>
States: [state · visual change · token changes · automatic in code? yes/no]
Tokens: [part · role · token · per mode verified]  · Token proposals: [from token-architecture]
Layout: <resizing, min/max, wrap/truncate, target size, breakpoints>
Accessibility: <role, name, keyboard model, focus, contrast per state and mode, announcements, ARIA pattern>
Content rules: <limits, capitalisation, truncation> (for UX Writer review)
Figma: <branch or draft page link> · Documentation: <link> · ds-linting: PASS
Code plan: [Figma property → code prop → type → default] · Code Connect: <plan> · Stories: [list]
Version: MAJOR | MINOR | PATCH · Changelog draft: <entry>
Library owner review: <merge and publish the branch; low reuse evidence, if any>
Decisions needed: None
```

## Quality checklist

- [ ] No new component was proposed where a lower rung of the reuse ladder works.
- [ ] Built only in a branch or draft page; the main library and product files were not changed.
- [ ] Every value is a token; no primitives, no raw values; every mode checked.
- [ ] Every state and content edge case is designed.
- [ ] The accessibility spec names a keyboard model and contrast per state.
- [ ] Figma property names match the code props.
- [ ] Documentation includes "when not to use".
- [ ] `ds-linting` passes on the component.
- [ ] The decision and its reasoning are logged; no gate question was raised.
- [ ] Publishing and merging are listed for library owner review, not done.

## References

Read from `references/`:
- `component-standards.md`: the team's definition of done for components, if it differs from the general one.
- `api-conventions.md`: property naming, variant versus property rules, and how Figma names map to code props.
- `documentation-template.md`: the team's component documentation template and where docs live.
- `accessibility-patterns.md`: approved interaction patterns and the team's accessibility level.
- `platform-guidelines.md`: platform rules for target size, density and native controls.
- Also `skills/ds-linting/references/source-of-truth.md` and `skills/ds-governance/references/governance-model.md`.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
