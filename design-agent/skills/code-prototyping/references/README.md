# References for `code-prototyping`

Your real production stack. stack.md is required before building.

Drop your team's material in this folder. The skill reads it before it starts and applies it over the general method in `SKILL.md`. Anything specific to your product or industry (regulation, domain patterns, tech stack, metrics, voice) belongs here, never in `SKILL.md`.

## Add these files

| File | What to put in it |
| --- | --- |
| `stack.md` | REQUIRED: framework, language, styling approach, state management, testing tools |
| `repo.md` | Repo URL, folder conventions, branch naming, PR template, CI checks |
| `component-library.md` | Coded component package, import paths, Storybook URL, theming provider |
| `preview-deployments.md` | How branch previews are created and protected |
| `feature-flags.md` | Flag system and naming |

## Tips

- Markdown is best. Links to Notion pages, Figma files or repo paths work too, as long as the connector can open them.
- Keep one topic per file and use the file names above, so the skill finds them.
- Never put credentials, API keys or personal data in this folder.

If this folder is empty, the skill uses the general method and tells the designer which reference would improve the result.
