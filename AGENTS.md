# AGENTS.md

Instructions for AI coding agents (and humans) working **on** this repository. People who only *use* the plugin should read [`design-agent/README.md`](design-agent/README.md).

## What this repo is

A Claude Code plugin marketplace with one plugin, `design-agent`. It gives a product design team a single `/design-agent` command. A **Design Lead** orchestrator runs work through seven phases (Discover, Define, Design, Prototype, Validate, Deliver, Learn) and delegates to six specialist subagents: UX Researcher, UX Designer, UI Designer, UX Writer, Design Engineer and Design System Designer. It uses 37 skills, has human gates, and saves to Notion and Jira.

```
.claude-plugin/marketplace.json     marketplace manifest (lists the plugin)
design-agent/                       the plugin
  .claude-plugin/plugin.json        plugin manifest (name, version, license…)
  .mcp.json                         connector placeholders, env vars only
  agents/*.md                       the six specialist subagents
  skills/design-agent/SKILL.md      the Design Lead orchestrator = /design-agent
  skills/<skill>/SKILL.md           workflow skills
  skills/<skill>/references/        team-specific material (README lists what goes there)
  templates/                        Notion page, Jira epic/task, validation report
scripts/check_plugin.py             structure checks (CI runs them)
```

## Architecture rules (don't break these)

1. **The orchestrator is a skill, not a command.** `design-agent/skills/design-agent/SKILL.md` must keep `name: design-agent`. Plugin commands are always namespaced (`/design-agent:design-agent`); a named plugin skill also answers to the bare `/design-agent`. Don't create a `commands/` folder.
2. **Only the Design Lead talks to the designer.** Subagents can't ask the user questions, so every human gate lives in the orchestrator skill. Every agent sets `disallowedTools: Agent, AskUserQuestion`, so routing stays with the Lead.
3. **The six human gates are explicit "STOP AND ASK" steps** in the orchestrator: intake, deliverable format (once per phase), code or Figma Make, go/no-go, Approved for Dev, final review. Never turn a gate into a default. The **UI Designer**, the **UX Writer** and the **Design System Designer** work without gates: they decide, log each decision with its reasoning, and return "Decisions needed: None". Don't add gates or gate answers before them. That's why the Design phase always delivers a Figma file (with no gate), and Approved for Dev is asked after the UI Designer's handoff spec (before any build work). A prototype comes only from the plan, never from a Design gate.
4. **Agents preload skills by namespaced name:** `skills:` entries are `design-agent:<skill>`. Every workflow skill is owned by at least one agent or by the Design Lead.
5. **Always the design system.** Visual outputs use only design system components and tokens, and the Design System Designer owns everything about the library: checks (including component usage), new components, tokens and governance. Missing components are flagged as library gaps and go to the Design System Designer, which decides how to close each one with the reuse ladder; they are never drawn as one-offs, new components are built only in a library branch, and publishing or merging is left to the library owners' review.
6. **Industry-agnostic.** Skills hold general methods only. Anything specific to one product, industry, regulation, tech stack, metric set or brand voice goes in a skill's `references/` folder, never in `SKILL.md`, agent files, templates or manifests. CI enforces a list of forbidden terms (`scripts/check_plugin.py`).
7. **Connectors fail loudly.** Every skill that needs a connector checks for it and says "Missing connector: <name>" instead of failing silently.
8. **No credentials anywhere.** `.mcp.json` values come from `${ENV_VARS}`. Never commit tokens, API keys or personal data, including in `references/`.

## File conventions

### SKILL.md

- Frontmatter on line 1: `name` (must equal the folder name), `description` (says *when* to use it and ends with "Used by the <role> (<phase>)."), `user-invocable: false` (every workflow skill; only the orchestrator is user-invocable), and `metadata: version: "x.y.z"`. `version` is **not** a top-level SKILL.md field.
- Sections, in this order: **Purpose, When to use, Inputs, Method** (numbered steps; step 1 checks connectors), **Knowledge** (frameworks and checklists written out in full), **Output** (exact format), **Quality checklist, References**.
- The References section ends with exactly this sentence: "If `references/` is empty, use the general method and tell the designer which reference would improve the result."
- Every skill folder has `references/README.md` listing the files a team should add.
- Keep SKILL.md under ~500 lines.

### Agent files (`design-agent/agents/*.md`)

- Frontmatter: `name`, `description`, `disallowedTools: Agent, AskUserQuestion`, `skills:` (namespaced list), `color`. Don't add a `tools` allowlist; it would block connectors from other sources, such as claude.ai organisation connectors.
- Sections: **Role, When the orchestrator calls me, Skills I use and in what order, Inputs I expect, Output I return, Handoff, Rules**, plus "Tools and connectors I need".
- Every agent returns the same structure: Result · Deliverable (phase, format, location) · Context updates · Gate input (if relevant) · Decisions needed · Handoff · Library gaps · Missing connectors and references.

## Common changes

- **Add a skill:**
  1. Create `design-agent/skills/<name>/SKILL.md` and `references/README.md`.
  2. Add the skill to an agent's `skills:` list (or to `LEAD_SKILLS` in `scripts/check_plugin.py` if the Design Lead runs it).
  3. Add it to the ownership tables in `skills/design-agent/SKILL.md`, `skills/request-routing/SKILL.md` and `design-agent/README.md`.
- **Move a skill to another role:** update both agents' `skills:` lists, the skill's description ("Used by…"), the tables above, and `context-handoff`'s handoff matrix.
- **Add an agent:** add `agents/<name>.md` and update the team table and phase map in the orchestrator, `request-routing` (ownership, fix routing, routing table), `context-handoff` (handoff matrix), the Notion template, and the READMEs.
- **Change a gate:** edit the orchestrator's Method and its gates table, `request-routing`'s deliverable-question table, and the READMEs.

## Before you commit

```bash
python3 scripts/check_plugin.py                  # structure, ownership, industry-agnostic, no secrets
claude plugin validate ./design-agent --strict   # Claude Code plugin format
claude plugin validate .                         # marketplace manifest
```

To try the plugin locally, run `claude --plugin-dir ./design-agent`, then type `/design-agent <request>`. To confirm agents preload their skills, run with `--debug` and look for `Preloaded skill 'design-agent:…'` in the debug log.

## Releases

- Use semantic versioning in `design-agent/.claude-plugin/plugin.json`. Bump `metadata.version` in each skill you change, and add an entry to `design-agent/CHANGELOG.md` (Keep a Changelog format).
- MAJOR: renamed or removed skills, agents or gates. MINOR: new skills, agents or optional behaviour. PATCH: wording and fixes.
