@AGENTS.md

## Claude Code notes

- This file applies when you work **on** the repository. It isn't part of the plugin: a CLAUDE.md inside a plugin folder is not loaded for people who install the plugin. Put workflow behaviour in skills and agents.
- Before you change plugin structure (manifests, frontmatter fields, agent or skill layout), check the current Claude Code docs on plugins, skills and subagents. Where they disagree with this repo, follow the docs and update `AGENTS.md`.
- Run `python3 scripts/check_plugin.py` and `claude plugin validate ./design-agent --strict` before you finish any change.
