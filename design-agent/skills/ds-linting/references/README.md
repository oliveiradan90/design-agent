# References for `ds-linting`

The rules to lint against. source-of-truth.md is required; it ships as a template.

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `source-of-truth.md` | REQUIRED: whether the Figma library or the GitHub repo is the source of truth, with links (template provided) |
| `lint-rules.md` | Extra team rules, severities, allowed overrides |
| `naming-conventions.md` | Layer, component and token naming |
| `exceptions.md` | Standing exceptions approved by the library owners |
| `usage-guidelines.md` | Links to each component's usage documentation, if it lives outside the library or Storybook |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
