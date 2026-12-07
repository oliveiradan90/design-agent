---
name: code-prototyping
description: Use when the designer chose a real code prototype at the build gate. Builds the prototype in the team's real production stack and coded component library, with routing, mocked state, feature flags and a branch preview deployed to a preview URL. Used by the Design Engineer (Prototype, pass 2).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Code prototyping

## Purpose

Build a prototype that behaves like the real product because it is made of the real product's parts: the production stack, the coded component library and the tokens. It is deployed to a preview URL that anyone can test.

## When to use

Only when the designer answered **"real production stack"** at the build gate, and preflight has passed (or the designer chose to continue with issues logged).

Good fit: realistic interactions, real data shapes, performance and feasibility questions, accessibility testing with real DOM, handing off code that engineering can reuse.

## Inputs

- Figma links, spec (states, events), copy, locale notes, the preflight report.
- The team's stack, repo, component library and deployment details (from references).
- Datasets (from `synthetic-data`, run next).
- Connectors: **GitHub** (required: repo, branch, PR). **Figma** (design context, Code Connect). A **preview deployment** service (from references). If GitHub is missing, say "Missing connector: GitHub" and build locally in a new folder, telling the designer the prototype is not deployed.

## Method

1. **Check connectors** and read the stack reference. If the stack reference is empty, STOP and return "Decision needed: which stack and repo should the prototype use?". Never pick a framework on your own.
2. **Branch:** create a prototype branch (`proto/<initiative-slug>`) from the main branch in the repo named in references, or in the team's prototype sandbox repo. Never commit to the main branch.
3. **Follow the repo's structure** and conventions (see Knowledge). Put the prototype behind a route and a feature flag.
4. **Read the design context** from Figma for each screen. Use Code Connect mappings to import the right coded components with the right props. Use the Figma connector's design-to-code skill if it requires one.
5. **Compose screens from coded library components only.** Tokens for every value, never raw values. A component with no code counterpart is listed as a gap and stood in for by the closest existing component, clearly labelled. Never hand-built.
6. **Routing:** one route per screen; deep links to each state (for example `?state=empty`) so testers can jump to any state.
7. **Mocked state:** a mock data layer (fixtures or a mock API) with switchable datasets per persona; simulate latency and errors (toggles for slow network, server error, offline).
8. **Feature flags:** the prototype is off by default in any shared environment; on in the preview.
9. **Analytics:** fire the spec's events to a console or debug sink (never production analytics).
10. **Run locally**, smoke-test every route and state, run the repo's lint, type checks and tests.
11. **Deploy to a preview URL** using the team's branch preview. Open a draft PR titled `[Prototype] <initiative>` linking to the Notion page.
12. **Return** the preview URL, branch, PR, how to switch datasets and states, and the known limitations.

## Knowledge

### Repo structure (general shape; the team's real structure comes from references)

- App shell and routing; feature folders; a shared component package (the coded design system); a token package; mocks and fixtures; tests; Storybook.
- Prototype code lives in its own feature folder or route group, so it can be deleted or promoted cleanly.

### Coded component library

- Import components from the design system package, never copy them.
- Use only documented props and variants (check Storybook and Code Connect).
- Theme and mode switching through the provider the library ships.
- No CSS overrides on library components; layout via the library's layout primitives or token-based spacing.

### Routing and mocked state

- Routes mirror the flow; the state is addressable by query parameter.
- Mock layer patterns: static fixtures, an in-memory store, or a request-interception mock; latency and error injection toggles.
- Persona switcher: a small debug panel, hidden behind a flag, that loads persona datasets.

### Feature flags and branch previews

- Flags wrap new routes and entry points; default off.
- Each branch gets a preview URL from the team's hosting; the preview uses mock data only, no production services and no real personal data.
- Previews may need access protection (team SSO or a password) per references.

### Deploying to a preview URL

Push the branch → the preview builds automatically (or trigger it as references describe) → check the build log → open the URL and smoke-test → share the URL in the PR and on the Notion page.

## Output

- **Working prototype** at a preview URL.
- Branch name and draft PR link.
- Route list with deep links to every state.
- How to switch personas, datasets, latency and errors.
- Known limitations and stand-ins (library gaps).
- Lint, type and test results.

## Quality checklist

- [ ] Built in the stack and repo from references, never one I chose.
- [ ] Only coded library components and tokens; no raw values, no CSS overrides on library components.
- [ ] Every spec state is reachable by a deep link.
- [ ] Mock data only; no production services or real personal data.
- [ ] Behind a feature flag, on a branch, in a draft PR.
- [ ] Preview URL works and was smoke-tested.

## References

Read from `references/`:
- `stack.md`: the team's real production stack (framework, language, styling approach, state management, testing tools). Required.
- `repo.md`: repo URL, folder conventions, branch naming, PR template, CI checks.
- `component-library.md`: package name, import paths, Storybook URL, theming provider.
- `preview-deployments.md`: how branch previews are created and protected.
- `feature-flags.md`: the flag system and naming.

If `references/` is empty, use the general method and tell the designer which reference would improve the result. (For this skill, `stack.md` is required before building: the Design Lead asks the designer.)
