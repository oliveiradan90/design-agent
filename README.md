# design-agent

**One command for a product design team's workflow in Claude Code.**

Type `/design-agent <what you need>`. A **Design Lead** works out which phases the request needs (Discover, Define, Design, Prototype, Validate, Deliver, Learn) and hands each step to the right specialist: **UX Researcher**, **UX Designer**, **UI Designer**, **UX Writer**, **Design Engineer** or **Design System Designer**. It stops to ask you at every decision that's yours to make. Everything lands on one Notion page, plus a Jira epic or task if you want one.

```
/design-agent Audit this screen for accessibility
/design-agent Spec and design the onboarding flow
/design-agent A new product area for small teams to share files
```

- **Not linear:** one specialist, a few, or the full run, in any order.
- **Human gates:** you choose the destination, every deliverable format, code or Figma Make, go/no-go and Approved for Dev, and you do the final review. The UI Designer, the UX Writer and the Design System Designer work without gates: they make their own calls, log them, and you can override them at the final review.
- **Always on-system:** every visual output uses only your design system's components and tokens. The Design System Designer checks every visual output against your Figma library or repo, including whether the right component is used, and decides how each library gap is closed, building new components by the library's rules in a library branch.
- **Industry-agnostic:** skills hold general methods. Your product's regulation, stack, metrics and voice go in each skill's `references/` folder.

## Install

In Claude Code:

```
/plugin marketplace add oliveiradan90/design-agent
/plugin install design-agent@design-team-plugins
```

Then connect your tools (Notion, Jira, Figma, Mobbin, GitHub, analytics, Playwright) and add your team's references. See the **[plugin README](design-agent/README.md)** for connector setup, the full skill list, the human gates, and which references to add first.

To update to a new version: refreshing the marketplace alone doesn't update a plugin that's already installed. Run both commands in a terminal, then restart Claude Code (open sessions keep the old version until then):

```bash
claude plugin marketplace update design-team-plugins
claude plugin update design-agent@design-team-plugins
```

To try it from a clone without installing:

```bash
git clone https://github.com/oliveiradan90/design-agent.git
cd design-agent
claude --plugin-dir ./design-agent
```

## What's in this repo

| Path | What it is |
| --- | --- |
| [`design-agent/`](design-agent/) | The plugin: Design Lead orchestrator, 6 agents, 37 skills, templates, connector placeholders |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | Marketplace manifest, so you can install with `/plugin marketplace add` |
| [`scripts/check_plugin.py`](scripts/check_plugin.py) | Structure checks run in CI |
| [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) | Conventions for anyone (human or AI) editing the plugin |

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md), then run the checks before opening a PR:

```bash
python3 scripts/check_plugin.py
claude plugin validate ./design-agent --strict
```

## Security and privacy

- Report vulnerabilities privately; see [SECURITY.md](SECURITY.md).
- The plugin collects no data; see [PRIVACY.md](PRIVACY.md).
- The plugin ships no credentials. Every connector secret comes from an environment variable.

## License

[MIT](LICENSE)
