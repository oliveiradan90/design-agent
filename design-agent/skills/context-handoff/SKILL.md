---
name: context-handoff
description: Use before delegating to any design-agent subagent (UX Researcher, UX Designer, UI Designer, UX Writer, Design Engineer, Design System Designer) and after each one returns. Reads and updates the shared brief, decision log and insight repository on the initiative's Notion page, and builds a handoff packet with only the context the next agent needs for its phase. Used by the Design Lead.
user-invocable: false
metadata:
  version: "1.0.0"
---

# Context handoff

## Purpose

Make sure no agent starts cold and no agent drowns. All agents share three things: the **brief**, the **decision log** and the **insight repository**, stored on the initiative's Notion page. This skill defines their structure, how to update them, and how to give each agent only the slice it needs.

## When to use

- Before every delegation (Design Lead step 4): build the handoff packet.
- After every agent returns (Design Lead step 5): apply its context updates.
- At the end of a run: make sure the three artifacts are complete and consistent.

## Inputs

- The Notion page URL (from `work-intake`).
- The execution plan (from `request-routing`).
- The gate answers so far.
- The returning agent's output, especially its **Context updates** block.
- Connector: **Notion** (to read and write the page). If missing, keep the three artifacts in the conversation as markdown, tell the designer "Missing connector: Notion", and give them the content at the end.

## Method

### Before delegating

1. **Read the current context** from the Notion page: brief, decision log, insight repository, and the links block.
2. **Select the slice** for the next agent using the handoff matrix below. Include gate answers relevant to it.
3. **Build the packet** in this exact format:

```
## Request
<the designer's request, verbatim>

## Phase and task
Phase: <Discover | Define | Design | Prototype | Validate | Deliver | Learn | Design system check>
Pass: <e.g. "UI Designer pass 1: composition", "Design System Designer: ds-preflight", "Design Engineer: build with real code", "Design System Designer: component-design for the stepper gap">
Skills to run: <from the plan, in order>

## Gate answers
<For the UI Designer, the UX Writer and the Design System Designer, write "None: works without gates" and list only the destination>
- Deliverable format for this phase: <answer>
- <other gates for this phase>: <answer>
- Destination: <Notion page | Jira epic "<name>", owner <person> | Jira task "<name>", owner <person>>

## Brief (slice)
<only the sections this agent needs>

## Relevant decisions
<decision log entries that constrain this agent>

## Relevant insights
<insight repository entries tagged for this agent's scope>

## Inputs from previous agents
<their handoff blocks, plus links. Within a phase, include the earlier steps (e.g. the UI Designer's pass 1 for the UX Writer)>

## Notion page
<URL>
```

4. **Keep it short.** Link to long material instead of pasting it. Never pass raw research data that contains personal information; pass anonymised insights.

### After an agent returns

5. **Parse the return.** Every agent returns: Result, Deliverable (phase, format, location), Context updates, Gate input (where relevant), Decisions needed, Handoff, Library gaps, Missing connectors and references.
6. **Apply context updates:**
   - Brief: update only the fields the agent changed; record the old value in the decision log.
   - Decision log: append new entries; never edit past entries (supersede them).
   - Insight repository: add new atomic entries; update confidence on existing ones and cite the new evidence.
7. **File the deliverable:** write it into the phase's section of the Notion page, tagged with the agent's role, or add a link there and in the links block.
8. **Raise decisions:** the Design Lead asks the designer about every "Decisions needed" item. Never resolve them on the designer's behalf. The UI Designer, the UX Writer and the Design System Designer work without gates and return "None": log their decisions as "Decided by <role>", and file the Writer's open items and the Design System Designer's library owner review items on the Notion page without asking.
9. **Collect gate inputs** for Validate (usability from the UX Researcher, accessibility from the UX Designer and the Design Engineer, the latest design system check from the Design System Designer) so `release-readiness` has all of them.
10. **Log what was asked and answered** at each gate as decision-log entries.

## Knowledge

### The brief

| Field | Content |
| --- | --- |
| Problem statement | Who has what problem, in what situation, and why it matters |
| How Might We | 1–3 HMW questions |
| Users and segments | Who is in scope; personas or JTBD references |
| Goals and success metrics | North Star contribution, HEART metrics, guardrails, targets |
| Scope | In scope / out of scope |
| Constraints | Technical, legal, brand, time, platform, markets and locales |
| Assumptions | Listed with risk (high / medium / low) and how each will be tested |
| Open questions | With owner |
| RACI | Responsible, accountable, consulted, informed |
| Status | Draft / Agreed / Changed (with date) |

### The decision log

Each entry: `ID · Date · Decision · Options considered · Rationale · Decided by (designer name, "gate: <gate>", "UI Designer", "UX Writer" or "Design System Designer") · Agent · Evidence links · Status (active / superseded by ID)`.

Rules:
- Append only. To change a decision, add a new entry that supersedes the old one.
- Every human gate answer is a decision entry.
- Agents propose; the designer decides. An agent recommendation is logged as "Recommended by <role>" (for example "Recommended by UX Designer"), never as a decision.
- Exception: the UI Designer, the UX Writer and the Design System Designer work without gates. Their choices are logged as "Decided by UI Designer", "Decided by UX Writer" or "Decided by Design System Designer", with the reasoning, and stay active unless the designer overrides them at the final review.

### The insight repository (atomic research)

Each entry is one of three types, linked together:
- **Observation:** what was seen or heard, with source and date (quote, metric, clip, ticket).
- **Insight:** an interpretation supported by one or more observations.
- **Recommendation:** what to do about an insight.

Fields: `ID · Type · Statement · Evidence (links to observations) · Source type (real users / analytics / synthetic / desk research) · Confidence (high / medium / low) · Segment or persona · Tags · Date · Agent (role)`.

Rules:
- Synthetic persona results are always `Source type: synthetic` and confidence at most `low`. They are hypotheses, not evidence.
- Confidence: **high** = several independent real sources agree; **medium** = one solid real source or several weak ones; **low** = one weak source or synthetic only.
- Never store personal data; anonymise names, emails and identifiers.

### Handoff matrix: what each agent needs, by phase

| Agent · phase | Brief | Decisions | Insights | From previous agents |
| --- | --- | --- | --- | --- |
| UX Researcher · Discover | Problem, users, open questions, constraints | Scope decisions | Existing insights on the topic (to avoid repeating research) | Learn findings, if any |
| UX Designer · Define | Whole brief | All active | High- and medium-confidence insights, JTBD | Researcher's insights report and benchmark |
| UI Designer · Design (pass 1) | Problem, users, constraints, scope, locales | Scope, IA and flow decisions | Insights tied to the flows being designed | UX Designer's spec, flows, IA; Writer's copy deck if copy-first |
| UX Writer · Design | Users, tone context, locales, markets | Terminology decisions | Language users use (quotes, search terms) | UI Designer's Figma links; UX Designer's glossary and IA labels |
| UI Designer · Design (pass 2) | Same as pass 1 | Same | — | Writer's copy, locale report, layout flags |
| Design System Designer · DS check | Constraints | DS exceptions, accepted gaps, earlier component decisions | — | Links to the output to check |
| Design System Designer · Prototype (preflight) | Constraints | DS exceptions, accepted gaps | — | Figma links for every screen in scope |
| Design System Designer · library gap or new component | Constraints, platforms, locales | Earlier component decisions, accepted exceptions | — | The library gap (need, where, closest, why not, proposed API), screens and spec states that need it |
| Design System Designer · tokens or governance | Constraints, themes and modes in scope | DS decisions, accepted exceptions | — | Token gaps or drift found by lint or code sync |
| Design Engineer · Prototype | Scope, constraints, locales | Design decisions, build gate answer | Personas for datasets | Figma links, spec states, copy keys and ICU messages, the Design System Designer's preflight result |
| UX Designer · Prototype (Make) | Scope, constraints | Build gate answer | Personas for datasets | Figma links, spec states, copy, preflight result |
| UX Researcher · Validate | Success metrics, users, markets | Gate criteria | Past real-user results; synthetic hypotheses | Prototype URL, datasets, limitations, feasibility risks |
| UX Designer · Validate | Markets, constraints | Accessibility policy decisions | — | Figma links, prototype URL |
| Design Engineer · Validate | — | — | — | Prototype URL, accessibility audit issues |
| Design Lead · release-readiness | Success criteria | Accepted risks | — | Gate inputs from Researcher, UX Designer, Design Engineer; latest DS check from the Design System Designer |
| UI Designer · Deliver | Scope, constraints | Go decision (Approved for Dev comes after this step) | — | Final Figma links, spec, validation report, a11y requirements |
| Design Engineer · Deliver | Constraints, metrics (analytics events) | Approved for Dev | — | Dev spec, Figma links, PRs, Jira item |
| Design Engineer · library code | Constraints | The Design System Designer's decision for the component or token | — | The proposal's property mapping, Code Connect plan, story list, token JSON |
| UI Designer · library gap | Constraints | The Design System Designer's gap decision | — | The gap, and what to use: the closest existing component, composition, extension, new component (library branch) or stand-in |
| UX Researcher · Learn | Success metrics, guardrails, baselines | Launch decisions | All insights on the topic | Release facts and analytics events from the Design Engineer |
| Design Lead · design-retro | Whole brief | Whole log | Whole repository | All agents' outputs |

## Output

- A handoff packet for the next agent (format above).
- The updated brief, decision log and insight repository on the Notion page.
- A list of decisions to ask the designer, if any.

## Quality checklist

- [ ] Each packet names the phase, pass and skills, and includes the gate answers for that phase.
- [ ] Each packet includes only that agent's slice; long content is linked.
- [ ] Every gate answer is in the decision log.
- [ ] No decision log entry was edited in place.
- [ ] Synthetic results are tagged and capped at low confidence.
- [ ] No personal data in the insight repository.

## References

Read from `references/`:
- `brief-template.md`: the team's own brief fields, if different.
- `decision-log-conventions.md`: ID format and who can decide what.
- `insight-tags.md`: the team's tag taxonomy (product areas, personas, journey stages).
- `data-handling.md`: what counts as personal data for the team and how to anonymise it.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
