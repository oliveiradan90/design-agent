# References for `request-routing`

Team rules that change which agents run.

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `team-routing-rules.md` | Overrides such as 'every flow change must pass Validate' or 'new markets always start with Discover' |
| `phase-definitions.md` | Your own names for phases and the definition of done for each |
| `example-requests.md` | Real requests from past runs and the plan that worked, to sharpen routing |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
