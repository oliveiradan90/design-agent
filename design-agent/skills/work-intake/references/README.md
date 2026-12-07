# References for `work-intake`

Where initiative pages and tickets go, and who can own them.

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `notion-settings.md` | Parent page or database for initiative pages, page properties, status values |
| `jira-settings.md` | Jira project key, issue type names (epic, task), required custom fields, labels, components |
| `team-directory.md` | Names and Jira usernames of the people who can be responsible for work |
| `notion-page-template.md (optional)` | Your own initiative page layout, if it differs from the plugin template |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
