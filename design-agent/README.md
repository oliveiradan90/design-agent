# design-agent

One shared, repeatable product design workflow for Claude Code.

Designers type **`/design-agent <request>`**. The **Design Lead** (the orchestrator) works out which phases the request needs (Discover, Define, Design, Prototype, Validate, Deliver, Learn) and which of six specialists does each step: UX Researcher, UX Designer, UI Designer, UX Writer, Design Engineer and Design System Designer. It asks the designer at every human gate, delegates the work (the UI Designer, the UX Writer and the Design System Designer work without gates), and saves everything to one Notion page (plus a Jira epic or task when asked). Every visual output uses only the team's design system, and the Design System Designer checks that the right components are used and that new ones follow the library's rules. The plugin holds general methods only; your product's specifics go in `references/` folders, so the same plugin works for any product in any industry.

```
/design-agent Audit this screen for accessibility
/design-agent Spec and design the onboarding flow
/design-agent A new product area for small teams to share files
```

---

## What's inside

| Part | Count | Where |
| --- | --- | --- |
| Design Lead: the orchestrator and the `/design-agent` entry point | 1 | `skills/design-agent/SKILL.md` |
| Specialist agents (subagents) | 6 | `agents/` |
| Skills | 37 (38 slots: `synthetic-data` is shared by the UX Designer and the Design Engineer) | `skills/<name>/` |
| Templates | 4 | `templates/` |
| Connector config | 7 servers | `.mcp.json` |

### The team

| Agent | Skills |
| --- | --- |
| **Design Lead** (orchestrator, main conversation) | work-intake, request-routing, context-handoff, release-readiness, design-retro |
| **UX Researcher** | research-planning, research-synthesis, competitive-benchmarking, synthetic-persona-testing, usability-testing, validation-reporting, continuous-insights, experiment-design, impact-reporting |
| **UX Designer** | brief-builder, opportunity-prioritization, information-architecture, flow-mapping, prd-to-spec, figma-make-prototyping, synthetic-data, accessibility-audit |
| **UI Designer** | ds-first-composition, design-critique, handoff-spec |
| **UX Writer** | ux-copy, localization |
| **Design Engineer** | code-prototyping, synthetic-data, feasibility-review, assistive-tech-simulation, code-sync, visual-qa |
| **Design System Designer** | ds-linting, ds-preflight, component-design, token-architecture, ds-governance |

### The flow

The phases stay the same. In each phase, the Design Lead calls the agents that own the work:

| Phase | Who does what | Deliverable question |
| --- | --- | --- |
| **Discover** | UX Researcher: research plan → competitor benchmark → synthetic friction scan → synthesis | Notion page, HTML page or FigJam file? |
| **Define** | UX Designer: brief → prioritisation → IA → flows → UX spec | Notion page, HTML page or FigJam file? |
| **Design** | UI Designer: screens → UX Writer: copy, localization → UI Designer: critique and fixes → Design System Designer: design system check | None: always a Figma file |
| **Prototype** | Design System Designer: library preflight → *build gate* → code (Design Engineer) or Figma Make (UX Designer) → data → feasibility → design system check | Figma Make or real code prototype? |
| **Validate** | UX Researcher: usability → UX Designer: accessibility audit → Design Engineer: assistive-tech walkthroughs → Design Lead: go/no-go recommendation → *gate* → UX Researcher: report | Notion page, FigJam file or Figma Slides? |
| **Deliver** | UI Designer: handoff spec (draft) → *Approved for Dev gate* → Design Engineer: code sync, visual QA → Design System Designer: design system check on the PRs | HTML page, Figma canvas file, Notion page or FigJam file? (asked with Approved for Dev) |
| **Learn** | UX Researcher: insights, experiments, impact → Design Lead: retro | Notion page, FigJam file, HTML page or Figma Slides? |
| *Design system work* (always on) | Design System Designer: checks after every visual output (including component usage), decides how each library gap is closed (new components in a library branch), tokens, governance → Design Engineer: code for new library components and tokens (draft PR) | None: the report goes on the Notion page; lint comments go on Figma and PRs |

### How it works

- **The Design Lead runs in the main conversation**, and is the only part that talks to the designer. Subagents can't ask questions mid-run, so the Lead asks every gate question before or between agent runs and passes the answers on. The Lead runs `release-readiness` and `design-retro` itself, because both need evidence from several agents and only the Lead sees all of it.
- **The six agents are subagents.** Each gets the request, the phase, the gate answers and the slice of shared context it needs. Each runs its skills (preloaded through the `skills` field) and returns a fixed structure: result, deliverable, context updates, gate input, decisions needed, handoff, library gaps, and missing connectors and references. Agents can't start other agents (`Agent` is in their `disallowedTools`), so all routing stays with the Lead.
- **Shared context:** the brief, the decision log and the insight repository live on the initiative's Notion page, organised by phase. Each output is tagged with the role that produced it.
- **Not linear:** `request-routing` can call one agent, a chain, or the full run, in any order. A no-go or a failed design system check goes straight to the agent that owns the fix.

### Human gates

The workflow stops and asks the designer at each of these. It never assumes the answer.

| Gate | Where | The designer decides |
| --- | --- | --- |
| Intake | Start | Notion page, Jira epic or Jira task (plus name and owner for Jira) |
| Deliverable format | Before the first agent in a phase that needs it | The format from that phase's list |
| Code or Figma Make | Prototype, after the Design System Designer's preflight | Real production stack, or Figma Make |
| Go / no-go | Validate, after the Design Lead's recommendation | Send to delivery, or back to fix |
| Approved for Dev | Deliver, after the UI Designer's handoff spec and before any build work | The design is ready to build |
| Final review | End | Approve the Notion page |

**Agents that work without gates.** The **UI Designer**, the **UX Writer** and the **Design System Designer** never wait on you. The UI Designer designs the screens in Figma, chooses between valid on-system layouts and logs why, and writes the handoff spec as a draft that you then approve at Approved for Dev. The Writer chooses terminology and tone, always writes the copy deck to the Notion page, and marks missing legal wording with a placeholder as an open item. The Design System Designer always reports on the Notion page, decides how each library gap is closed with the reuse ladder (closest existing component, composition, extension, new component in a library branch, or backlog with a stand-in), and lists publishing and merging for the library owners' own review. Their decisions are in the decision log and in the final summary, so you can override any of them.

---

## Install

### For the whole team (recommended)

The plugin is published in a public marketplace. Each designer runs this in Claude Code:

```
/plugin marketplace add oliveiradan90/design-agent
/plugin install design-agent@design-team-plugins
```

To install it for everyone automatically, an admin can add the marketplace and enable the plugin in the project's `.claude/settings.json` (shared through version control) or in managed settings. See the Claude Code docs on plugin marketplaces and settings.

If your team customises the plugin (for example, removing connectors you don't use), fork [the repo](https://github.com/oliveiradan90/design-agent) and add your fork instead: `/plugin marketplace add <your-org>/<your-fork>`. Keep your `references/` material in your own private fork or folder; never commit secrets.

### Update to a new version

Refreshing the marketplace alone doesn't update a plugin that's already installed. Run both commands in a terminal, then restart Claude Code (open sessions keep the old version until then):

```bash
claude plugin marketplace update design-team-plugins
claude plugin update design-agent@design-team-plugins
```

To check which version you have: `claude plugin list`.

### To try it locally

```
claude --plugin-dir ./design-agent
```

### Check it

```
claude plugin validate ./design-agent
```

---

## Connectors (one-time admin setup)

The plugin ships with `.mcp.json` placeholders. It contains **no credentials**. Every value comes from an environment variable, and some have defaults.

| Server | Used for | Variables | Default URL |
| --- | --- | --- | --- |
| `notion` | Initiative pages, shared context, Notion deliverables | `NOTION_MCP_URL` (optional) | Notion's hosted MCP server |
| `jira` | Epics, tasks, QA tickets | `JIRA_MCP_URL` (optional) | Atlassian's hosted MCP server |
| `figma` | Library, variables, Code Connect, Figma/FigJam/Slides/Make files | `FIGMA_MCP_URL` (optional) | Figma's hosted MCP server |
| `mobbin` | Real competitor screens, flows, sections; benchmark collections | `MOBBIN_MCP_URL`, `MOBBIN_API_KEY` | none: set it |
| `github` | Token files, component code, Storybook, PRs | `GITHUB_TOKEN`, `GITHUB_MCP_URL` (optional) | GitHub's hosted MCP server |
| `analytics` | Baselines, segments, funnels, experiment results | `ANALYTICS_MCP_URL`, `ANALYTICS_API_KEY` | none: set it |
| `playwright` | Browser automation for synthetic personas, accessibility walkthroughs, visual QA | none (needs Node.js for `npx`) | local |

**An admin connects each one once for the whole team:**

1. **Decide where each connector comes from.** If your organisation already provides a connector through claude.ai (organisation connectors) or another plugin, delete that entry from `design-agent/.mcp.json` so designers don't see it twice. The skills look for *any* connected server with the right capability, not a specific server name.
2. **Set the shared, non-secret variables** (`MOBBIN_MCP_URL`, `ANALYTICS_MCP_URL`, any URL overrides) once, in managed settings or the project's shared `.claude/settings.json`, under `env`.
3. **Handle secrets outside the repo.** Use your secrets manager or each designer's own environment for `GITHUB_TOKEN`, `MOBBIN_API_KEY` and `ANALYTICS_API_KEY`. Never commit them, and never put them in `references/`.
4. **OAuth servers** (Notion, Jira, Figma): the admin configures the server once, here, and each designer signs in once with `/mcp` the first time it's used.
5. **Analytics**: point `ANALYTICS_MCP_URL` at the MCP server of your analytics tool. If you don't have one, delete the entry; the UX Researcher will say the connector is missing and ask for exports instead.
6. **Remove what you don't use.** A placeholder with no value fails to connect. That's harmless, because every skill checks its connectors and says which one is missing ("Missing connector: Mobbin…") instead of failing silently.
7. **Check** with `/mcp` in a Claude Code session.

---

## Use it

```
/design-agent <what you need>
```

1. The Design Lead asks where the result should live (Notion page, Jira epic or Jira task). For Jira it also asks the name and the person responsible.
2. It shows a one-line plan, for example: `Plan: Define [UX Designer] → Design [UI Designer → UX Writer → UI Designer] → DS check [Design System Designer].`
3. It asks for the deliverable format before the agents that need it, plus each phase's gates.
4. Agents do the work. You answer any decisions they raise (go/no-go, and so on). The UI Designer, the UX Writer and the Design System Designer don't stop to ask: they decide layouts, terminology and library gaps themselves and log each decision with its reasoning, which you can override at the final review.
5. Everything is saved to the Notion page; the Jira item is created and linked.
6. You approve the page or request changes.

The full name `/design-agent:design-agent` also works. Use it if another plugin or skill also defines `/design-agent`.

---

## Add your team's references

Every skill has a `references/` folder with a `README.md` that lists exactly which files to add: design system docs and tokens, voice and tone, industry and legal rules, personas and JTBD, architecture and API docs, metric definitions, and templates. Skills read these before they start and apply them over the general method.

Start with the files that unlock the most:

| File | Why |
| --- | --- |
| `skills/ds-linting/references/source-of-truth.md` | Tells the Design System Designer whether the Figma library or the GitHub repo defines the rules (template provided) |
| `skills/release-readiness/references/gate-criteria.md` | Your go/no-go criteria (defaults provided) |
| `skills/work-intake/references/notion-settings.md`, `jira-settings.md` | Where pages and tickets go |
| `skills/code-prototyping/references/stack.md`, `skills/code-sync/references/stack.md` | Your production stack; required before any code is written |
| `skills/ux-copy/references/voice-and-tone.md`, `legal-phrasing.md` | Voice and required wording |
| `skills/brief-builder/references/metrics-catalogue.md` | Metric definitions used across the workflow |
| `skills/accessibility-audit/references/markets.md` | The accessibility laws that apply to you |

If a folder is empty, the skill uses its general method and tells the designer which reference would improve the result.

**Rule:** anything specific to one product or industry (regulation, domain patterns, tech stack, metrics, voice) goes in `references/`, never in a `SKILL.md`. That keeps the plugin reusable across teams.

---

## Layout

```
design-agent/
├── .claude-plugin/plugin.json
├── .mcp.json
├── README.md
├── CHANGELOG.md
├── agents/                 ux-researcher, ux-designer, ui-designer, ux-writer, design-engineer, design-system-designer
├── skills/
│   ├── design-agent/       the Design Lead (/design-agent orchestrator)
│   └── <skill>/            SKILL.md + references/README.md  (37 workflow skills)
└── templates/              Notion page, Jira epic, Jira task, validation report
```

## Notes on Claude Code behaviour

- **Why the orchestrator is a skill, not `commands/design-agent.md`:** plugin commands are always namespaced (`/design-agent:design-agent`). A plugin skill with a `name` field can also be called by its bare name, so designers can type `/design-agent`. The Claude Code docs also recommend skills over command files for new work.
- **Skill versions** are stored as `metadata.version` in each SKILL.md, because `version` is not a SKILL.md frontmatter field. The plugin version lives in `plugin.json`.
- **Skills are hidden from the `/` menu** (`user-invocable: false`), so designers have one entry point. The orchestrator and agents still load them.

## Privacy

The plugin collects no data. See the [Privacy policy](https://github.com/oliveiradan90/design-agent/blob/main/PRIVACY.md). Support and issues: <https://github.com/oliveiradan90/design-agent/issues>.

## License

MIT. See [LICENSE](LICENSE). Source and issues: <https://github.com/oliveiradan90/design-agent>.
