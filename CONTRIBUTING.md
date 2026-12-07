# Contributing

Thanks for helping improve **design-agent**. Contributions of all sizes are welcome: typo fixes, sharper methods in a skill, new skills, better routing examples.

## Ground rules

- **Keep it industry-agnostic.** Skills describe general methods. Anything specific to a product, industry, regulation, tech stack, metric set or brand voice belongs in a team's own `references/` folder, not in this repo. If you want to share domain-specific material, describe *what kind* of reference a team should add in the skill's `references/README.md`.
- **Keep the human gates.** Agents prepare; the designer decides. PRs that remove or auto-answer a gate won't be merged.
- **Keep the design system rule.** Visual outputs use only design system components and tokens; gaps are flagged, never drawn.
- **No secrets, no personal data.** Not in `.mcp.json`, not in examples, not in references.

The full conventions are in [`AGENTS.md`](AGENTS.md). If you use an AI coding agent, it reads that file too.

## How to contribute

1. **Open an issue first** for anything bigger than a small fix, such as a new skill, a new agent, a changed gate or a moved skill, so we can agree on the approach.
2. **Fork and branch** from `main`.
3. **Make the change** following the conventions in `AGENTS.md` (SKILL.md sections, frontmatter, ownership tables).
4. **Run the checks:**
   ```bash
   python3 scripts/check_plugin.py
   claude plugin validate ./design-agent --strict
   ```
5. **Try it:** `claude --plugin-dir ./design-agent`, then run `/design-agent <a request that exercises your change>`.
6. **Update the changelog and versions:** add an entry under an "Unreleased" heading in `design-agent/CHANGELOG.md`, and bump `metadata.version` in each skill you changed.
7. **Open a pull request.** Describe what changed and why, and paste the output of the checks.

## What makes a good skill change

- Methods are written out in full (steps, checklists, formulas), not only named.
- The Method starts with a connector check and says exactly what to do when a connector is missing.
- The Output section gives an exact format another agent can consume.
- The Quality checklist can be verified.
- Claims about standards (WCAG, research methods, statistics) are accurate. Cite sources in the PR if you change them.

## Code of conduct

Be kind, assume good intent, and keep feedback about the work. Harassment of any kind isn't tolerated.
