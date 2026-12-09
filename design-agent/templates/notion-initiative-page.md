# {{Initiative title}}

| Field | Value |
| --- | --- |
| Status | In progress · Ready for review · Approved · Changes requested |
| Destination | Notion page · Jira epic · Jira task |
| Responsible | {{person named at intake, or "—" for a Notion page}} |
| Jira | {{key + link, or "—"}} |
| Started | {{yyyy-mm-dd}} |
| Request | > {{the designer's /design-agent request, verbatim}} |

## Execution plan

{{Plan: Phase [Agent → Agent] → Phase [Agent] (DS check after X). Skipping Y: reason.}}

| Phase | Run? | Agents | Deliverable format (gate answer) | Status |
| --- | --- | --- | --- | --- |
| Discover | yes / no | UX Researcher | | |
| Define | yes / no | UX Designer | | |
| Design | yes / no | UI Designer, UX Writer | Figma file (always) | |
| Prototype | yes / no | Design System Designer (preflight), Design Engineer, UX Designer (Make) | Figma Make / real code | |
| Validate | yes / no | UX Researcher, UX Designer, Design Engineer, Design Lead | | |
| Deliver | yes / no | UI Designer, Design Engineer | (Approved for Dev: yes / no) | |
| Learn | yes / no | UX Researcher, Design Lead | | |
| Design system checks and work | always on | Design System Designer; Design Engineer (code for new library components and tokens) | Notion page (no gate) | |

---

## Brief

| Field | Content |
| --- | --- |
| Problem statement | |
| How Might We | |
| Users and segments | |
| Goals and success metrics | North Star contribution · HEART · guardrails · baselines · targets |
| Scope | In · Out · Later |
| Constraints | |
| Assumptions | (importance × evidence; riskiest first) |
| Open questions | (owner, date) |
| RACI | R · A · C · I |
| Status | Draft · Agreed · Changed ({{date}}) |

## Decision log

Append only. To change a decision, add a new entry that supersedes the old one.

| ID | Date | Decision | Options considered | Rationale | Decided by | Agent (role) | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-001 | | Destination: {{Notion page / Jira epic / Jira task}} | | | Designer (gate: intake) | Design Lead | | active |

## Insight repository

| ID | Type (observation / insight / recommendation) | Statement | Evidence | Source type (real users / analytics / desk / synthetic) | Confidence | Segment | Tags | Date | Agent |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Synthetic results are hypotheses: source type "synthetic", confidence at most "low".

---

## Discover

**UX Researcher:** {{research plan, insights report, benchmark matrix, Mobbin collection, synthetic friction points, or "Not run in this plan"}}

## Define

**UX Designer:** {{brief, prioritised opportunities, IA, flows (FigJam), UX spec}}

## Design

**UI Designer:** {{Figma links per screen and state, component mapping, layout decisions, critique, library gaps}}
**UX Writer:** {{copy deck, locale overflow report, terminology decisions, open items (strings needing legal review)}}

## Prototype

**Design System Designer:** {{preflight report, library gaps and how each was closed}}
**Design Engineer:** {{code prototype URL, datasets, feasibility risk list}}
**UX Designer:** {{Figma Make prototype, datasets, prompt log (if Make was chosen)}}

## Validate

**UX Researcher:** {{usability findings, metrics, validation report link}}
**UX Designer:** {{accessibility score and issues}}
**Design Engineer:** {{assistive-technology walkthrough log and DOM fixes}}
**Design Lead:** {{release-readiness recommendation}}

| Gate run | Date | Recommendation | Designer decision | Fixes routed to |
| --- | --- | --- | --- | --- |

## Deliver

Approved for Dev: {{by, date}}
**UI Designer:** {{dev spec, acceptance criteria (Draft until Approved for Dev)}}
**Design Engineer:** {{code sync PRs, Storybook updates, QA report, tickets}}

## Learn

**UX Researcher:** {{friction dashboard, digest, experiment plan or readout, outcome report}}
**Design Lead:** {{retro notes, decision-log cleanup}}

## Design system checks

**Design System Designer:** {{lint results per phase (including component usage), token audits and proposals, health report, Figma ↔ repo mismatches}}

| Phase checked | Date | Result | Blocking | Warnings | Usage issues | Link |
| --- | --- | --- | --- | --- | --- | --- |

### Library gaps

| Gap (need · where) | Closest existing component | Design System Designer decision (closest existing / compose / extend / new component / backlog + stand-in) | Reasoning | Link (Figma branch) | Status (built in branch / in library owner review / published / coded) |
| --- | --- | --- | --- | --- | --- |

### Library owner review

{{items only the library owners can do: merge and publish branches, deprecations, new standing exceptions. Not a gate in this run}}

**Design Engineer:** {{coded counterparts of new components and tokens: draft PRs, stories, Code Connect}}

---

## Links

| Type | Link | Owner |
| --- | --- | --- |
| Figma file | | UI Designer |
| Figma library branch | | Design System Designer |
| FigJam file | | UX Researcher / UX Designer |
| Figma Slides | | UX Researcher |
| HTML page | | |
| Prototype | | Design Engineer / UX Designer |
| Mobbin collection | | UX Researcher |
| Pull requests | | Design Engineer |
| Jira | | Design Lead |

## Missing connectors and references

{{What was missing during the run, and which reference files would improve the next run}}

## Final review

| Field | Value |
| --- | --- |
| Decision | Approve · Request changes |
| Reviewer | |
| Date | |
| Requested changes | |
