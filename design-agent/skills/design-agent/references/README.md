# References for `design-agent` (the Design Lead orchestrator)

The Design Lead has no references of its own. Its team settings live in the references folders of the skills it uses:

| Folder | What to put there |
| --- | --- |
| `skills/work-intake/references/` | `notion-settings.md` (parent page or database for initiative pages), `jira-settings.md` (project key, issue types, fields, labels), `team-directory.md` (who can own work) |
| `skills/request-routing/references/` | `team-routing-rules.md` (for example "every flow change must pass Validate"), `phase-definitions.md`, `example-requests.md` |
| `skills/context-handoff/references/` | `brief-template.md`, `decision-log-conventions.md`, `insight-tags.md`, `data-handling.md` |
| `skills/release-readiness/references/` | `gate-criteria.md` (go/no-go criteria, defaults provided), `risk-acceptance.md`, `release-process.md` |
| `skills/design-retro/references/` | `retro-preferences.md`, `pattern-library.md`, `insight-tags.md`, `decision-log-conventions.md` |

Never put credentials, API keys or personal data in a references folder.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
