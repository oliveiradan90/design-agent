# Changelog

All notable changes to this plugin are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the plugin uses [Semantic Versioning](https://semver.org/).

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
