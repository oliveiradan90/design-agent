# References for `synthetic-data`

Your data model and test-data rules.

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `data-model.md` | Entities, fields, constraints, allowed values |
| `segments.md` | Segment distributions (aggregates only) |
| `test-data-rules.md` | Reserved test ranges, forbidden content |
| `domain-values.md` | Domain-specific value ranges and statuses |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
