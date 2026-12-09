# Changelog

All notable changes to this plugin are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the plugin uses [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-09

### Removed

- **Library-gap gate.** The Design Lead no longer stops to ask how a library gap is handled.
- **Figma-or-prototype gate.** The Design phase always delivers a Figma file. The Prototype phase runs only when the plan includes it (the request asks for a prototype, or a later step such as a usability test needs one); the code-or-Figma-Make gate still applies. The Design Lead now has six human gates.
- **Design system report format question.** Design system reports always go on the Notion page; lint comments still go on the Figma file or PR.

### Changed

- The **UI Designer** works without human gates. It chooses between valid on-system layouts itself and logs the choice with its reasoning, always puts screens in the Figma file, and returns "Decisions needed: None".
- The **UX Writer** works without human gates. It chooses terminology and tone itself and logs them with its reasoning, always writes the copy deck to the Notion page and the copy to the Figma text layers, and marks missing legal wording with a "[Legal review needed: …]" placeholder under a new "Open items" section instead of raising a decision.
- The **Design System Designer** works without human gates. It decides how each library gap is closed with the reuse ladder (closest existing component, composition, extension, new component in a library branch, or backlog with a stand-in), logs each decision with its reasoning, and returns "Decisions needed: None". Publishing, merging, deprecations and new standing exceptions go under a new "Library owner review" section for the library owners' own review, never as a gate. It never grants one-time exceptions.
- **Approved for Dev** is now asked after the UI Designer's handoff spec instead of before Deliver. `handoff-spec` writes the spec as "Draft: awaiting Approved for Dev"; the Design Lead marks it Approved and creates the Jira sub-tasks only after the designer approves. No build work starts before the approval. The Deliver deliverable question is asked together with it, for the Design Engineer's outputs.
- The deliverable-format question is asked before the first agent in a phase that needs it, not before the phase starts.
- Phases or steps that run only the UI Designer, the UX Writer or the Design System Designer skip the deliverable-format question.
- The Design Engineer builds the coded counterpart of new library components and tokens in a draft PR linked to the library branch, without waiting for an approval in the run.
- The final review summary lists the decisions the UI Designer, the UX Writer and the Design System Designer made, so the designer can override them.
- `component-design`, `ds-preflight`, `token-architecture`, `ds-governance`, `ds-first-composition`, `release-readiness`, `ux-copy`, `code-sync`, `handoff-spec`, `request-routing` and `context-handoff` follow the gate-free flow. The Design Engineer agent builds library code without waiting for approval and never merges it. The UI Designer swaps in whatever the Design System Designer decided.
- `design-retro`: patterns that need a new component go to the Design System Designer (it still named the Design Engineer).
- Notion template: the library-gaps table records the Design System Designer's decision and reasoning, plus a "Library owner review" block; the UX Writer's section lists terminology decisions and open items; the UI Designer's sections list layout decisions and mark the dev spec Draft until Approved for Dev.
- READMEs and `AGENTS.md`: six gates, and the three agents that work without gates.
- Every changed skill's `metadata.version` is now 1.0.0.

## [0.3.0] - 2026-12-08

### Added

- **Design System Designer** agent. It owns everything about the design system: the always-on checks, the library preflight before prototypes, new components, tokens and governance.
- `component-design` skill: creates new components, variants, properties and patterns by the library's rules. It climbs a reuse ladder first (use as is → compose → extend → new component → new pattern), then defines anatomy, API, every state, token bindings, layout, accessibility and content rules, builds the component only in a Figma library branch, documents it (including "when not to use"), and plans its coded counterpart. It returns a proposal and never publishes the library.
- **Component usage checks** in `ds-linting`: the right component for the job, allowed variant and property combinations, nesting, content limits and outdated instances, checked against each component's own documentation.
- **Library-gap gate** in the Design Lead: whenever an agent reports a missing component, variant or token, the designer chooses to design a new component, use the closest existing one, or log it for the backlog.
- `request-routing` examples for design system work: a new component request, a component-usage check and a dark-mode token request.
- `usage-guidelines.md` in `skills/ds-linting/references/README.md`: where teams point the lint to each component's usage rules.

### Changed

- `ds-linting`, `ds-preflight` and `ds-governance` moved from the Design Engineer to the Design System Designer; `token-architecture` moved from the UI Designer.
- The Design Engineer now focuses on code: prototypes, feasibility, assistive-technology walkthroughs, code sync and visual QA, plus building the coded counterpart of approved library components and tokens (`code-sync`).
- The UI Designer applies design system fixes in the screens and swaps in components decided at the library-gap gate.
- Fix routing: problems in a component or token itself go to the Design System Designer; lint fixes in screens go to the UI Designer.
- The Design Lead now has eight human gates (library gap added). Its team table, phase map, plan example and gates table name the Design System Designer for design system checks, prototype preflight and Deliver lint.
- `ds-first-composition`: missing components go through the library-gap gate to `component-design` instead of being drawn as one-offs.
- `release-readiness`: library-level fixes go to the Design System Designer through the library-gap gate.
- `context-handoff`: new handoff matrix rows for the Design System Designer (checks, preflight, new components, tokens, governance), the Design Engineer's library code and the UI Designer's library-gap swaps.
- `work-intake`: the role list includes the Design System Designer.
- Notion template: a library-gaps table, a component-usage column in the design system checks, the Figma library branch link and the Design System Designer's sections. The validation report lists the Design System Designer as a fix owner.
- READMEs and `AGENTS.md`: six agents, 37 skills, eight gates.
- Plugin icon redrawn with six role nodes.
- Every changed skill's `metadata.version` is now 0.3.0.

## [0.2.0] - 2026-12-07

### Changed

- Replaced the eight phase-based agents with five role-based agents: **UX Researcher**, **UX Designer**, **UI Designer**, **UX Writer** and **Design Engineer**. The 36 skills are distributed across these roles.
- The phases stay the same: Discover, Define, Design, Prototype, Validate, Deliver, Learn. The orchestrator is now the **Design Lead**, which maps each phase to the agents that own its steps (see the phase map in `skills/design-agent/SKILL.md`).
- The Design Lead runs `release-readiness` (go/no-go recommendation) and `design-retro` itself, because both need evidence from several agents.
- Deliverable-format questions are now asked once per phase, and the answer applies to every agent working in that phase.
- The always-on design system checks moved from the Design System Agent to the Design Engineer (`ds-linting`, `ds-governance`). Token work moved to the UI Designer (`token-architecture`).
- `synthetic-data` is now shared by the Design Engineer (code prototypes) and the UX Designer (Figma Make prototypes). `synthetic-persona-testing` is now owned only by the UX Researcher.
- No-go fixes and design system failures now go to the agent that owns the fix: UI Designer, UX Writer, UX Designer or Design Engineer.
- The Notion initiative page is now organised by phase, and each output is tagged with the role that produced it.
- `request-routing` and `context-handoff` were rewritten for phases and roles. Every skill description now names its owner.

### Removed

- The agents `discovery`, `definition`, `design`, `prototype`, `validation`, `delivery`, `learn` and `design-system`.

## [0.1.0] - 2026-12-04

### Added

- `/design-agent` orchestrator (`skills/design-agent/SKILL.md`) with seven human gates: intake, deliverable format, Figma or prototype, code or Figma Make, go/no-go, Approved for Dev, final review.
- Orchestrator skills: `work-intake`, `request-routing`, `context-handoff`.
- Eight subagents: Discovery, Definition, Design, Prototype, Validation, Delivery, Learn, Design System (always on).
- 33 agent skills, with `synthetic-persona-testing` shared by Discovery and Validation. Each has a `references/README.md` listing the team material to add.
- `skills/ds-linting/references/source-of-truth.md` template and `skills/release-readiness/references/gate-criteria.md` with the default gate criteria.
- Templates: Notion initiative page, Jira epic, Jira task, validation report.
- `.mcp.json` placeholders for Notion, Jira, Figma, Mobbin, GitHub, analytics and Playwright (no credentials).
- Marketplace manifest one level up (`../.claude-plugin/marketplace.json`) for team installs.
