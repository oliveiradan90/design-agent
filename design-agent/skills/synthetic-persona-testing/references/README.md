# References for `synthetic-persona-testing`

Real data to ground synthetic personas (used by the UX Researcher in Discover and Validate).

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `segments.md` | Analytics segment definitions and sizes (aggregates only) |
| `personas-and-jtbd.md` | Your real personas and jobs to be done |
| `support-themes.md` | Recurring support ticket themes |
| `test-accounts.md` | How to get test credentials for the live product and prototypes (never real customer accounts) |
| `past-test-results/` | Real-user test results, for the reliability check in the Validate use |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
