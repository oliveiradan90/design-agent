---
name: work-intake
description: Use at the start and end of every /design-agent run to ask where the result should live (Notion page, Jira epic or Jira task), collect the name and owner, create the initiative's Notion page from the template, and create the linked Jira epic or task. Used by the Design Lead.
user-invocable: false
metadata:
  version: "0.3.0"
---

# Work intake

## Purpose

Give every piece of design work one home. Every request gets a Notion initiative page that holds the shared context and every output. When the designer asks for it, the work is also tracked as a Jira epic or task assigned to a named person and linked back to the page.

## When to use

- **Start of a run** (Design Lead step 1): ask the intake question and create the Notion page skeleton.
- **End of a run** (Design Lead step 6): complete the Notion page and create the Jira epic or task.
- When the designer asks to move an existing piece of work to a different destination.

## Inputs

- The designer's request (the `/design-agent` arguments).
- The intake answers: destination, plus name and owner for Jira.
- Templates: `${CLAUDE_PLUGIN_ROOT}/templates/notion-initiative-page.md`, `jira-epic.md`, `jira-task.md`.
- Team settings from `references/`: Notion parent location, Jira project key, issue types, field names, label conventions.
- Connectors: **Notion** (required for the page) and **Jira** (required for epics and tasks).

## Method

1. **Check connectors.** Look for a connected Notion server (tools that create and update pages) and, if Jira may be needed, a connected Jira or Atlassian server. If one is missing, tell the designer: "Missing connector: Notion (or Jira). I'll prepare the content for you to paste; an admin can connect it as described in the plugin README." Continue with the fallback; never stop silently.
2. **Ask the intake question. HUMAN GATE: STOP AND ASK** with AskUserQuestion: "Where should the result of this work live?" Options: Notion page · Jira epic · Jira task.
3. **Ask the follow-up questions for that destination. STOP AND ASK. Never guess them:**
   - Notion page: none.
   - Jira epic: initiative name; who is responsible.
   - Jira task: task name; who is responsible.
   If the person named cannot be found in Jira, show the closest matches and ask the designer to pick one.
4. **Name the initiative.** Use the Jira name if given; otherwise derive a short title from the request (verb + object, at most 8 words) and show it in the plan line. The designer can rename it at final review.
5. **Create the Notion page skeleton** from `notion-initiative-page.md`: fill the header (title, status "In progress", destination, owner, date, request), leave each agent section with "Not run in this plan" or "Pending", and create empty brief, decision log and insight repository sections. Put it under the parent from `references/notion-settings.md`; if none is set, create it as a private page and tell the designer which reference to add. Record the page URL in the shared context.
6. **During the run**, the Design Lead (via `context-handoff`) writes each output, or a link to it, into its phase's section, tagged with the agent's role.
7. **At the end, complete the page:** fill or link every section, complete the links block (Figma, FigJam, Figma Slides, HTML, prototype URLs), and set the status to "Ready for review".
8. **Create the Jira item** if chosen, from `jira-epic.md` or `jira-task.md`:
   - **Summary:** the initiative or task name the designer gave.
   - **Assignee:** the person the designer named.
   - **Description:** from the template: problem, scope, outcome, agents run, key decisions, open questions.
   - **Link:** the Notion page URL, as a web link and in the description.
   - Project, issue type and labels from `references/jira-settings.md`. If the project key is not set, STOP and ask the designer which Jira project to use.
9. **Link back:** add the Jira key and URL to the Notion page header.
10. **Confirm:** report the Notion URL and Jira key for the Design Lead's final review gate.

## Knowledge

### The three destinations

| Destination | Use when | Extra questions | What gets created |
| --- | --- | --- | --- |
| Notion page | Exploration, research, audits, anything without a delivery commitment | None | Notion initiative page |
| Jira epic | A multi-step initiative that spans several tickets or sprints | Initiative name; who is responsible | Notion page + Jira epic linked to it |
| Jira task | A single, bounded piece of work | Task name; who is responsible | Notion page + Jira task linked to it |

The Notion page is always created: it is the home of the shared context. Jira tracks the work; Notion holds the work.

### Notion initiative page structure

From `templates/notion-initiative-page.md`:
1. Header: title, status, destination, owner, Jira link, date, original request.
2. Execution plan: the routing line and the agents run.
3. Brief.
4. Decision log.
5. Insight repository.
6. One section per phase: Discover, Define, Design, Prototype, Validate, Deliver, Learn, plus Design system checks. Each output is tagged with the agent that produced it (UX Researcher, UX Designer, UI Designer, UX Writer, Design Engineer, Design System Designer, Design Lead).
7. Links block: Figma, FigJam, Figma Slides, HTML pages, prototypes, Mobbin collections, PRs.
8. Final review: approval status, approver, date, requested changes.

Statuses: `In progress` → `Ready for review` → `Approved` (or `Changes requested`).

### Jira fields

| Field | Epic | Task |
| --- | --- | --- |
| Summary | Initiative name from the designer | Task name from the designer |
| Assignee | Person named by the designer | Person named by the designer |
| Issue type | Epic (or the team's equivalent from references) | Task (or the team's equivalent) |
| Description | Problem, scope, success metrics, agents run, decisions, open questions, Notion link | Goal, acceptance criteria, Notion link |
| Link | Notion page as a web link | Notion page as a web link |
| Labels | `design-agent` plus team labels from references | `design-agent` plus team labels |
| Parent | — | Parent epic, if the designer names one |

### Writing rules

- Summaries are short, specific and start with an outcome or object ("Onboarding flow: spec and screens"), never "Design stuff".
- Descriptions never paste whole outputs; they summarise and link to Notion.
- Never assign to someone the designer did not name.

## Output

- A Notion initiative page (URL) built from the template, with the shared-context sections in place.
- When chosen, a Jira epic or task (key and URL) with summary, assignee, description and a link to the Notion page; the Notion page links back to it.
- If a connector is missing: the full page and ticket content as markdown, plus "Missing connector: …".

## Quality checklist

- [ ] The intake question was asked; the answer was not assumed.
- [ ] For Jira, the name and owner came from the designer.
- [ ] The Notion page follows the template and every section is present.
- [ ] Every non-Notion deliverable is linked from the links block.
- [ ] The Jira item links to the Notion page and the page links back.
- [ ] Missing connectors and references were reported to the designer.

## References

Read from `references/` before step 5:
- `notion-settings.md`: parent page or database for initiative pages, page properties, status values.
- `jira-settings.md`: project key, issue types, required custom fields, labels, components.
- `team-directory.md`: names and Jira usernames of the people who can own work.
- A custom page template, if the team has one; it overrides the plugin's template section order.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
