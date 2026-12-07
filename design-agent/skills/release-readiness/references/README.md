# References for `release-readiness`

Your go/no-go gate. gate-criteria.md ships with the defaults; edit it.

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `gate-criteria.md` | Your go/no-go criteria (provided with defaults: edit to configure) |
| `risk-acceptance.md` | Who may accept which risks |
| `release-process.md` | What happens after go |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
