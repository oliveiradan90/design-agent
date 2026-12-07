# Privacy policy

**design-agent** is a Claude Code plugin made of instructions (skills and agents), templates and connector configuration. It has no servers, collects no data, and sends nothing to the plugin's authors.

## What happens to your data

- **Claude Code** runs the plugin on your machine. Your prompts and the content Claude reads are handled under the terms that apply to your Claude account or your organisation's agreement with Anthropic.
- **Connectors.** When you use them, the workflow reads from and writes to tools your team connects: Notion, Jira (Atlassian), Figma, Mobbin, GitHub, Playwright (local browser automation), and an analytics tool you choose. Data sent to those services is governed by each provider's own privacy policy and by your organisation's agreements with them. The plugin only uses connectors your administrator has set up.
- **Local files.** Anything your team adds to a skill's `references/` folder stays where you put it. Don't put credentials or personal data there.

## What the workflow is instructed to do

- Anonymise participant and customer data in research outputs, and keep personal data out of insight repositories and analytics events.
- Use synthetic data only in prototypes, never production personal data.
- Follow the consent and retention rules your team provides in `references/`.

## Contact

Questions about this policy: open an issue on this repository. For sensitive matters, use the private reporting route in [SECURITY.md](SECURITY.md).
