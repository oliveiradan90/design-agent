---
name: flow-mapping
description: Use when an idea needs to be explained as a flow to stakeholders. Picks the right kind of diagram for the audience (user or task flow, swimlane, user story map, journey map, service blueprint, state diagram), then draws it in FigJam with consistent notation. Used by the UX Designer (Define).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Flow mapping

## Purpose

Explain an idea with the one or two diagrams that make it obvious to the people who need to understand it, covering happy paths, unhappy paths and decisions, so nothing is left to imagination.

## When to use

- "Map the flow…", "journey map…", "how does this work end to end…", "who does what…".
- Before design, to agree the logic.
- When several actors or systems are involved.

## Inputs

- The brief, spec and insights (JTBD, pain points, emotions).
- The audience for the diagram (designers, engineers, executives, operations).
- Actors and systems involved.
- Connectors: **Figma** (FigJam) is required for the deliverable. Optional: **Notion**. If Figma is missing, say "Missing connector: Figma (FigJam)" and return Mermaid source the designer can paste into FigJam.

## Method

1. **Check connectors.** Follow the Figma connector's own diagram skill before generating diagrams.
2. **Name the audience and the question** the diagram must answer.
3. **Choose the flow type** with the table below. Usually one main diagram plus at most one supporting one.
4. **List the elements**: steps, decisions, actors, systems, states, emotions, as the type requires.
5. **Draw the happy path first**, then add the unhappy paths: errors, cancellation, timeouts, empty data, permission denied, offline.
6. **Mark decision points** with clear yes/no or option labels.
7. **Annotate** pain points, opportunities and open questions, linked to insight IDs.
8. **Draw in FigJam** with the notation conventions below. Use Mermaid for flowcharts, sequence diagrams and state diagrams; use FigJam shapes for journey maps, story maps and blueprints.
9. **Check readability**: one screen wide where possible, left-to-right or top-to-bottom, a legend included.
10. **Return** the FigJam links and a short reading guide.

## Knowledge

### Choosing the flow

| Diagram | Best explains | Audience | Elements |
| --- | --- | --- | --- |
| User flow | The path one user takes through screens to reach a goal | Designers, PMs, engineers | Entry point, screens, actions, decisions, exits; happy and unhappy paths |
| Task flow | One task, linear, without branching by user type | Designers | Steps in order |
| Swimlane diagram | Who does what, and the handoffs between actors and systems | Cross-functional teams, operations | One lane per actor or system; steps; handoffs crossing lanes |
| User story map | What to build and in what release | Product teams, planning | Backbone of activities (left to right); user tasks under each; stories stacked by priority; horizontal release slices |
| User journey map | The experience over time, including emotions | Executives, whole team | Stages; actions; thoughts; emotions curve; pain points; opportunities; touchpoints |
| Service blueprint | How the front stage experience is delivered by the back stage | Service and operations, engineering | Customer actions; front-stage actions; line of visibility; back-stage actions; support processes; physical evidence |
| State diagram | How an object or screen changes state | Engineers, designers on complex components | States; transitions; triggers; guards |

Rules of thumb: explaining logic → user flow. Explaining collaboration → swimlane. Explaining priorities → story map. Explaining experience and emotion → journey map. Explaining operations → blueprint. Explaining a complex object → state diagram.

### Unhappy-path checklist

Validation error · system error · network loss / offline · timeout · empty result · partial data · permission denied · session expired · user cancels or goes back · duplicate submission · interrupted midway (resume?) · external dependency fails.

### Notation conventions

- Rounded rectangle = start or end; rectangle = screen or step; diamond = decision; parallelogram = input or output; cylinder = data store.
- Arrows labelled with the action or condition.
- Colour carries meaning only together with a label (accessible). Use one colour each for: happy path, error path, system step, annotation.
- Swimlanes: one lane per actor, named with a role, not a person; handoffs are arrows crossing lanes.
- Story map: backbone at the top as verbs ("Find", "Compare", "Decide"), release lines labelled "Release 1 / MVP", "Release 2".
- Journey map: emotion curve on a fixed scale (–2 to +2), each pain point linked to evidence.

### Mermaid patterns

```mermaid
flowchart LR
  A([Start]) --> B[Screen: Enter details]
  B --> C{Valid?}
  C -- Yes --> D[Screen: Review]
  C -- No --> E[Inline error] --> B
  D --> F([Done])
```

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit
  Submitted --> Approved: approve
  Submitted --> Rejected: reject
  Rejected --> Draft: edit
  Approved --> [*]
```

Swimlane: `sequenceDiagram` with one participant per actor, or a FigJam board with horizontal lanes.

## Output

- The chosen flows in **FigJam** (links), each with a title, the audience, the question it answers, a legend, and the date.
- Mermaid source for each Mermaid-based diagram (in the Notion section).
- A reading guide: 3–5 bullets on what to notice, the open questions and the decisions needed.

## Quality checklist

- [ ] The flow type fits the audience and the question.
- [ ] Unhappy paths were checked against the checklist.
- [ ] Every decision has labelled branches.
- [ ] Swimlanes have one lane per actor.
- [ ] Pain points and opportunities link to evidence.
- [ ] Colour is never the only carrier of meaning.

## References

Read from `references/`:
- `figjam-templates.md`: links to the team's journey map, blueprint and story map templates.
- `actors-and-systems.md`: the roles and systems involved in the product.
- `domain-processes.md`: required steps (for example regulatory checks) that must appear in flows.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
