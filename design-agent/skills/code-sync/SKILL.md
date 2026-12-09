---
name: code-sync
description: Use when designs and code must stay in step during delivery. Maps tokens to code, scaffolds component usage in the team's front-end stack and coded component library, maintains Code Connect mappings, and keeps Storybook docs (CSF stories, args, controls) and component API docs current. Used by the Design Engineer (Deliver, and library code for new components and tokens from the Design System Designer).
user-invocable: false
metadata:
  version: "1.0.0"
---

# Code sync

## Purpose

Keep the design and the code describing the same thing: the same tokens, the same component APIs, the same documentation, so what engineers build matches what designers designed.

## When to use

- During Deliver, after the UI Designer's dev spec.
- "Update Storybook", "scaffold the components", "map this to code", "add Code Connect".
- When `ds-governance` finds Figma and code drift on components used in this initiative.
- After the Design System Designer builds a new component or token with `component-design` or `token-architecture` (no gate): build the coded counterpart in a draft PR linked to the library branch, for the library owners' review, from the property mapping (Figma property → code prop → type → default), the Code Connect plan and the story list. Use the proposal's names exactly; any change to the API goes back to the Design System Designer.

## Inputs

- The dev spec; Figma links; Code Connect map; token source.
- The team's front-end stack, repo and coded component library (from references).
- Connectors: **GitHub** (required: branch, PR), **Figma** (Code Connect, variables). If GitHub is missing, say "Missing connector: GitHub" and return the changes as patch files. If Figma is missing, say "Missing connector: Figma. Code Connect not updated".

## Method

1. **Check connectors** and read the stack and repo references. If the stack reference is missing, STOP and return "Decision needed: which repo and stack?". Never choose one.
2. **Branch:** `design-sync/<initiative-slug>` from the main branch. Never commit to the main branch.
3. **Token-to-code mapping:** confirm that every token in the spec exists in the code token package with the same name and value per mode. Report any missing or different tokens to `token-architecture`; don't add tokens ad hoc.
4. **Scaffold component usage:** for each screen, create the file structure and compose library components with the props from the spec (layout and wiring only; business logic stays with engineering).
5. **Code Connect:** add or update mappings for components used, so Figma shows the right code snippet (follow the Figma connector's Code Connect skill).
6. **Storybook:** add or update stories for any new or changed component usage or pattern: one story per meaningful state, args for props, controls for variants, docs page with usage guidance.
7. **Component API docs:** props table (name, type, default, description), slots, events, accessibility notes, do and don't.
8. **Run** the repo's lint, type checks, tests and Storybook build.
9. **Open a draft PR** with a description linking the Jira ticket, the Figma frames and the Notion page, with screenshots.
10. **Return** the PR links, the mapping report and any drift found.

## Knowledge

### Token-to-code mapping

- One token source generates all platforms (for example DTCG JSON → a transform tool → CSS custom properties, platform-specific constants).
- Names map predictably: `color.text.primary` → `--color-text-primary` (CSS) → `colorTextPrimary` (JS) → platform equivalents.
- Modes (light/dark, brands, densities) map to themes or classes, never to separate token names.
- Code uses semantic tokens only; primitives stay inside the token package.

### Code Connect

- Links a Figma component to a code component and maps Figma properties to props (variant → enum prop, boolean → boolean prop, instance swap → slot or icon prop, text → children or label prop).
- Keep mappings next to the component code; review them when the component API changes.
- Unmapped Figma properties are listed as drift.

### Storybook (CSF)

- **Component Story Format:** a default export with component metadata (title, component, args, argTypes, parameters); named exports for each story.
- **Args:** the props of a story; shared defaults in the default export; stories override only what changes.
- **Controls:** generated from argTypes; define control types for enums (select or radio), booleans and text.
- One story per meaningful state (default, each variant, disabled, loading, error, long content, RTL).
- Docs page: description, when to use / when not to, accessibility notes, links to Figma.
- Interaction tests and accessibility checks per story when the repo uses them.

### Component API docs

| Section | Content |
| --- | --- |
| Overview | What it is, when to use it, when not to |
| Props | Name, type, default, required, description |
| Slots / children | What can go inside |
| Events | Name, payload, when it fires |
| States | Visual and behavioural states |
| Accessibility | Role, keyboard, ARIA, announcements |
| Examples | Links to stories |
| Figma | Link to the component and Code Connect status |

## Output

- **Scaffolded components** (draft PR link): screens composed from library components with spec props.
- **Current Storybook docs** (stories, args, controls, docs pages) in the same or a separate PR.
- **Code Connect updates.**
- **Mapping report:** tokens matched / missing / different; components mapped / unmapped; drift for `ds-governance`.
- CI results.

## Quality checklist

- [ ] Stack and repo come from references, never chosen by the agent.
- [ ] Semantic tokens only; no raw values; no new tokens added ad hoc.
- [ ] Library components imported, never copied or overridden.
- [ ] Every new state has a story.
- [ ] Code Connect is updated for the components used.
- [ ] Draft PR only; no merge, no push to the main branch.

## References

Read from `references/`:
- `stack.md`: the front-end stack and coded component library. Required.
- `repo.md`: repo, folders, branch and PR conventions, CI.
- `tokens-pipeline.md`: token source, transform tool, outputs.
- `storybook.md`: Storybook URL, conventions, addons used.
- `code-connect.md`: where mappings live.

If `references/` is empty, use the general method and tell the designer which reference would improve the result. (For this skill, `stack.md` is required before writing code: the Design Lead asks the designer.)
