# Security policy

## Reporting a vulnerability

Please **don't open a public issue** for security problems.

Report them privately through GitHub: go to the repository's **Security** tab and choose **Report a vulnerability**. We aim to acknowledge reports within 7 days.

Please include what you found, how to reproduce it, and the impact you expect.

## Scope

This repository contains instructions (skills and agents) and configuration for Claude Code. It contains no server code. Relevant issues include:

- Instructions that could make the workflow leak data between connectors (for example, copying personal data from research or analytics into public outputs).
- Instructions that could make an agent bypass a human gate, push to a main branch, merge, or deploy to production.
- Connector configuration (`design-agent/.mcp.json`) that could expose credentials or send data to an unexpected host.
- Prompt-injection paths: content read from connectors (Notion pages, tickets, Figma files, web pages) that could steer an agent into unintended actions.

Vulnerabilities in Claude Code itself or in third-party MCP servers (Notion, Atlassian, Figma, Mobbin, GitHub, Playwright, your analytics tool) should go to their maintainers.

## Handling credentials

The plugin never ships credentials. Every secret in `.mcp.json` comes from an environment variable. If you find a committed secret, report it privately as described above.
