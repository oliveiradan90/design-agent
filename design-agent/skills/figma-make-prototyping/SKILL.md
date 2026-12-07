---
name: figma-make-prototyping
description: Use when the designer chose Figma Make at the build gate. Prompts Figma Make to build an interactive prototype connected to the team's design system library, with interactions and motion using duration and easing tokens. Also explains when Make beats code. Used by the UX Designer (Prototype).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Figma Make prototyping

## Purpose

Build a fast, interactive, on-system prototype in Figma Make, so the team can test flows and interactions without engineering effort.

## When to use

Only when the designer answered **"Figma Make"** at the build gate, and preflight has passed (or the designer chose to continue with issues logged).

## Inputs

- Figma links for the screens and states; spec (states, micro-interactions); copy; datasets.
- The design system library to connect.
- Connectors: **Figma** (required: Make files, library, design context). If Figma is missing, or the connector cannot create or edit Make files, say "Missing connector capability: Figma Make" and return a ready-to-paste Make prompt pack (steps 3–6) for the designer to run by hand.

## Method

1. **Check connectors** and what the Figma connector can do with Make files. Follow the connector's own required skills.
2. **Create or open the Make file** named `<initiative> – prototype`.
3. **Connect the design system library** so Make uses library components and variables. Confirm it is connected before the first prompt.
4. **Attach context:** the Figma frames to build from, the spec states, the copy and datasets.
5. **Prompt in small steps** (see prompting guide): structure first, then states, then data, then interactions, then motion.
6. **Interactions and motion:** wire each micro-interaction from the spec; use motion tokens for duration and easing; respect reduced motion.
7. **Check against the library after each step:** components are library components, values are tokens. Correct drift with a follow-up prompt that names the right component or token.
8. **Load datasets** from `synthetic-data` and add a persona or state switcher if needed.
9. **Test every path** (happy and unhappy) in preview.
10. **Return** the Make link, what's covered, the switcher instructions and the limitations.

## Knowledge

### Prompting Figma Make

- One goal per prompt; build up iteratively.
- Name library components and tokens explicitly: "Use the library's Button, primary variant, for 'Save changes'. Use the `space.inset.md` token for padding."
- Attach the source frames, don't describe them from memory.
- State constraints up front: "Use only components and variables from the connected design system. Do not create custom components or hardcoded colours."
- Describe behaviour as states and transitions: "When the form is submitted with an empty email field, show the error state of the email field with this message…"
- Give data as structured lists or JSON.
- After each result: review, then correct with a targeted prompt ("Replace the custom card with the library Card component, elevated variant").
- Keep a prompt log in the Notion section, so the prototype can be rebuilt.

### Connecting the design system library

- Connect the published library (or library package) so Make has the team's components and variables.
- Check that the right modes (theme, density) are active.
- If a needed component is missing in the library, flag it as a gap and use the closest existing component. Never let Make invent one.

### Interactions and motion

- Use motion tokens: durations (for example short ~100–150 ms for small feedback, medium ~200–300 ms for transitions, long ~300–500 ms for large surfaces) and easing (standard, enter / decelerate, exit / accelerate), from the design system.
- Enter with deceleration, exit with acceleration; exits are faster than entrances.
- Animate transform and opacity; avoid layout-shifting animations.
- Respect reduced motion: replace movement with fades or instant changes.
- Every interaction has feedback within about 100 ms.

### When Make beats code

| Choose Figma Make when | Choose code when |
| --- | --- |
| Speed matters more than fidelity of data and performance | Real data shapes, performance or latency are being tested |
| Testing flow logic, layout and interaction concepts | Accessibility testing with screen readers needs real semantics |
| Many quick variants to compare | Engineering will reuse the code |
| No engineering capacity | Complex state, validation logic or integrations |
| Stakeholder demos and early usability tests | Testing at scale or for long periods |

## Output

- **Figma Make prototype** link.
- Coverage: screens, states and paths included (and excluded).
- How to switch personas, datasets and states.
- Prompt log.
- Library gaps and stand-ins; limitations (for example "not suitable for screen-reader testing").

## Quality checklist

- [ ] The library was connected before building.
- [ ] Only library components and variables; drift corrected.
- [ ] All spec states reachable.
- [ ] Motion uses duration and easing tokens; reduced motion respected.
- [ ] Happy and unhappy paths tested.
- [ ] Prompt log saved.

## References

Read from `references/`:
- `make-setup.md`: how the team's library is connected to Make, and which file or space to use.
- `motion-tokens.md`: the design system's duration and easing tokens.
- `make-prompt-library.md`: prompts that have worked well for the team.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
