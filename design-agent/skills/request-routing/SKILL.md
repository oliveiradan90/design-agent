---
name: request-routing
description: Use after intake in every /design-agent run. Decides which phases a request needs (Discover, Define, Design, Prototype, Validate, Deliver, Learn), which specialist agents run each step and in what order, and which phases to skip, then produces a one-line execution plan. Also use to route no-go fixes and the designer's requested changes to the agent that owns them. Used by the Design Lead.
user-invocable: false
metadata:
  version: "1.0.0"
---

# Request routing

## Purpose

Turn a free-text design request into the shortest execution plan that fully serves it. The plan names the phases and, within each phase, the specialist agents and skills. The workflow isn't linear: a plan can be one agent, a chain, or the full run, in any order. The designer never needs to know who does what.

## When to use

- Step 2 of the Design Lead's run, after intake.
- When an agent's return needs another agent: a no-go fix, a design system FAIL, a token gap, or a library gap (the Design System Designer decides how to close it).
- When the designer requests changes at the final review.

## Inputs

- The designer's request, verbatim.
- What already exists: the brief, insights and decisions on the Notion page, plus any Figma, prototype or ticket links in the request.
- The intake destination. It hints at scope: a Jira task usually means a narrower plan.

## Method

1. **Extract intent.** Find the verbs (research, compare, define, spec, map, design, write, translate, prototype, test, audit, hand off, build, measure, lint) and the objects (screen, flow, feature, product area, component, token, copy, metric).
2. **Check what already exists.** For each phase, ask whether its output already exists and can be trusted (validated insights, an agreed brief, finished screens, a prototype). If it does, skip the phase and say why.
3. **Map intent to owners.** Use the ownership table: each kind of request maps to a phase, an agent and a skill.
4. **Decide whether one agent is enough or a chain is needed**, using the signals below.
5. **Order the steps.** Phases go in workflow order (Discover → Define → Design → Prototype → Validate → Deliver → Learn) unless the request says otherwise; for example, "measure what shipped, then rethink" is Learn → Discover. Within a phase, follow the step order in the phase map.
6. **Add the design system check.** After every step that produces or changes a visual output (UI Designer, UX Writer in Figma, a prototype build, code sync), add a Design System Designer `ds-linting` step. For lint, component, token or library requests, use the Design System Designer on its own, plus the Design Engineer (`code-sync`) when a new library component or token needs code.
7. **Add the loops.**
   - Validate no-go: owning agent(s) → design system check → Validate again.
   - Design system FAIL: owning agent → check again.
   - Library gap: Design System Designer (`component-design`, decides how to close it) → UI Designer (swap in what it decided) and, for a new component or token, Design Engineer (`code-sync`, draft PR) → check again. No gate.
   - Learn → Discover, when the request is about closing the loop.
8. **Write the plan line:** `Plan: Phase [Agent → Agent] → Phase [Agent]. Skipping X: reason.` Show it to the designer and continue. Routing is not a gate; each phase's deliverable gate comes next.
9. **Only if the request is truly ambiguous** (two readings lead to very different plans), ask one clarifying question with AskUserQuestion, offering both readings. Don't ask when one reading is clearly more likely.

## Knowledge

### The team

| Agent | Owns |
| --- | --- |
| Design Lead (orchestrator) | work-intake, request-routing, context-handoff, release-readiness, design-retro |
| UX Researcher | research-planning, research-synthesis, competitive-benchmarking, synthetic-persona-testing, usability-testing, validation-reporting, continuous-insights, experiment-design, impact-reporting |
| UX Designer | brief-builder, opportunity-prioritization, information-architecture, flow-mapping, prd-to-spec, figma-make-prototyping, synthetic-data, accessibility-audit |
| UI Designer | ds-first-composition, design-critique, handoff-spec |
| UX Writer | ux-copy, localization |
| Design Engineer | code-prototyping, synthetic-data, feasibility-review, assistive-tech-simulation, code-sync, visual-qa |
| Design System Designer | ds-linting, ds-preflight, component-design, token-architecture, ds-governance |

### Ownership: who handles each kind of request

| Kind of request | Phase | Agent | Skill(s) |
| --- | --- | --- | --- |
| Plan research, write a screener or interview guide | Discover | UX Researcher | research-planning |
| Make sense of interviews, notes or tickets | Discover | UX Researcher | research-synthesis |
| Compare competitors, find patterns, do a teardown | Discover | UX Researcher | competitive-benchmarking |
| Quick friction scan of a live product with synthetic users | Discover | UX Researcher | synthetic-persona-testing |
| Frame the problem, write a brief, set metrics | Define | UX Designer | brief-builder |
| Prioritise opportunities, score a backlog | Define | UX Designer | opportunity-prioritization |
| Sitemap, navigation, taxonomy, card sort, tree test | Define | UX Designer | information-architecture |
| User flow, journey map, story map, blueprint, state diagram | Define | UX Designer | flow-mapping |
| Turn a PRD into a UX spec; list states and events | Define | UX Designer | prd-to-spec |
| Design screens with the library | Design | UI Designer | ds-first-composition |
| Write or review copy | Design | UX Writer | ux-copy |
| Check layouts in other languages and locales | Design | UX Writer | localization |
| Critique a design | Design | UI Designer | design-critique |
| Check designs against the library before prototyping | Prototype | Design System Designer | ds-preflight |
| Build a code prototype | Prototype | Design Engineer | code-prototyping |
| Build a Figma Make prototype | Prototype | UX Designer | figma-make-prototyping |
| Fill a prototype with realistic or edge-case data | Prototype | Design Engineer (code) / UX Designer (Make) | synthetic-data |
| Check technical feasibility or performance risk | Prototype | Design Engineer | feasibility-review |
| Usability test | Validate | UX Researcher | usability-testing |
| Pre-test with synthetic personas | Validate | UX Researcher | synthetic-persona-testing |
| Accessibility audit, WCAG check | Validate | UX Designer | accessibility-audit |
| Keyboard and screen-reader walkthrough | Validate | Design Engineer | assistive-tech-simulation |
| Is it ready? Go/no-go | Validate | Design Lead | release-readiness |
| Write up test results | Validate | UX Researcher | validation-reporting |
| Dev handoff spec, acceptance criteria | Deliver | UI Designer | handoff-spec |
| Scaffold components, update Storybook, Code Connect | Deliver | Design Engineer | code-sync |
| Build the coded counterpart of a new library component or token | DS work | Design Engineer | code-sync |
| Visual QA against the build | Deliver | Design Engineer | visual-qa |
| Friction dashboard, weekly insight digest | Learn | UX Researcher | continuous-insights |
| Design an A/B test or read results | Learn | UX Researcher | experiment-design |
| Report outcomes after launch | Learn | UX Researcher | impact-reporting |
| Run a retro, clean the decision log | Learn | Design Lead | design-retro |
| Lint a file or PR against the library; is this the right component? | DS check | Design System Designer | ds-linting |
| Create a component, variant, property or pattern | DS work | Design System Designer | component-design |
| Token audit or proposal, theming, modes | DS work | Design System Designer | token-architecture |
| Library health, Figma/code sync, deprecations, library changelog | DS work | Design System Designer | ds-governance |

### Routing fixes (no-go, design system FAIL, requested changes)

| The fix is about | Goes to |
| --- | --- |
| Layout, visual hierarchy, component choice, states missing in screens; lint fixes in screens (wrong component, detached instance, wrong token) | UI Designer |
| Wording, errors, labels, alt text, locale overflow | UX Writer |
| Flow logic, IA, navigation, interaction, scope or spec gaps | UX Designer |
| Code, DOM and ARIA, performance, prototype bugs, data | Design Engineer |
| A component or token that is itself wrong (its states, contrast, API or docs) | Design System Designer (component-design or token-architecture) |
| Missing component, variant or token | Design System Designer (component-design): it decides between the closest existing component, a composition, an extension, a new component or the backlog; then the UI Designer swaps it in |
| A new library component or token that needs code | Design Engineer (code-sync, draft PR) |

### Deliverable questions (asked word for word at each phase's gate)

Record these exact questions in the plan. They are format choices; never replace them with open-ended questions. The answer applies to every agent in the phase, except the UI Designer, the UX Writer and the Design System Designer, which work without gates and have fixed outputs. Ask it before the first agent in the phase that needs it. When a phase or step runs only those three agents, there is no deliverable question.

| Phase | Deliverable question | Extra gates |
| --- | --- | --- |
| Discover | Notion page, HTML page or FigJam file? | — |
| Define | Notion page, HTML page or FigJam file? | — |
| Design | None: always a Figma file (all its agents work without gates) | — |
| Prototype | Figma Make prototype or real code prototype? | Asked after the Design System Designer's preflight (the code-or-Make gate) |
| Validate | Notion page, FigJam file or Figma Slides? | Go/no-go after release-readiness |
| Deliver | HTML page, Figma canvas file, Notion page or FigJam file? Asked with Approved for Dev, for the Design Engineer's outputs | Approved for Dev after the UI Designer's handoff spec, before any build work |
| Learn | Notion page, FigJam file, HTML page or Figma Slides? | — |
| Design system checks and work | None. The report goes on the Notion page; lint comments go on the Figma file or PR; new components are built in a Figma library branch | None. The Design System Designer decides library gaps itself |
| UI Designer steps | None. Screens go in the Figma file; the handoff spec goes on the ticket and the Notion page (Draft until Approved for Dev) | None. Layout choices are logged, not asked |
| UX Writer steps | None. The copy deck goes on the Notion page; copy goes into the Figma text layers | None. Legal-review needs are open items, not gates |

### Signals that one agent is enough

- The request names one artifact and one action ("audit this screen", "write the error copy", "lint this PR", "create a tooltip component").
- The input already exists and only needs one transformation.
- The request is a check, a review or an audit, not a creation.
- The destination is a Jira task with a narrow name.

### Signals that a chain is needed

- The request says "and", "then" or "end to end" ("spec and design", "design and test").
- The object is new: a new flow, feature, product area or market.
- The output depends on an input that doesn't exist yet (designing without a brief, testing without a prototype).
- The request mentions a launch, a release or engineering.

### Which phases to skip

| Skip | When |
| --- | --- |
| Discover | Validated, recent insights exist for this problem, or the request is a narrow change to an existing screen |
| Define | An agreed brief or spec already exists and the request doesn't change scope |
| Design | The request is research, measurement, or a check on something that already exists |
| Prototype | The request doesn't ask for a prototype and nothing later needs one (no usability test of an interaction, no feasibility question), or the request is static (copy, critique, spec) |
| Validate | Never skip it before Deliver for new flows. Skip it for research-only or spec-only work |
| Deliver | No build is planned, or the design isn't Approved for Dev |
| Learn | Nothing has shipped yet |

Within a phase, skip steps that aren't needed. For example, a copy-only request in Design runs only the UX Writer (plus the design system check if Figma changes). Always say what was skipped and why. Never skip Validate before Deliver for a new or changed user flow without asking the designer.

### Routing table (examples)

| # | Request | Plan |
| --- | --- | --- |
| 1 | "Audit this screen for accessibility" | Validate [UX Designer (accessibility-audit) → Design Engineer (assistive-tech-simulation, if a live URL) → UX Researcher (validation-reporting)] |
| 2 | "Spec and design the onboarding flow" | Define [UX Designer] → Design [UI Designer → UX Writer → UI Designer] → DS check [Design System Designer] |
| 3 | "A new product area" | Discover [UX Researcher] → Define [UX Designer] → Design [UI Designer → UX Writer → UI Designer] → DS check → Prototype [Design System Designer preflight → build gate → Design Engineer or UX Designer] → DS check → Validate [UX Researcher → UX Designer → Design Engineer → Design Lead → UX Researcher] → Deliver [UI Designer → Design Engineer] → DS check → Learn [UX Researcher → Design Lead] |
| 4 | "What are competitors doing for account recovery?" | Discover [UX Researcher (competitive-benchmarking)] |
| 5 | "Synthesise these 12 interview transcripts" | Discover [UX Researcher (research-synthesis)] |
| 6 | "Write the brief for reducing sign-up drop-off" | Define [UX Designer (brief-builder)] |
| 7 | "Which of these 9 opportunities should we do first?" | Define [UX Designer (opportunity-prioritization)] |
| 8 | "Our navigation is confusing, fix the IA" | Discover [UX Researcher (synthetic-persona-testing)] → Define [UX Designer (information-architecture)] → Design [UI Designer → UX Writer → UI Designer] → DS check |
| 9 | "Map the journey for a customer cancelling their subscription" | Define [UX Designer (flow-mapping)] |
| 10 | "Turn this PRD into a spec" | Define [UX Designer (prd-to-spec)] |
| 11 | "Rewrite the error messages on the settings page" | Design [UX Writer (ux-copy)] → DS check (if Figma changed) |
| 12 | "Will this layout work in German and Arabic?" | Design [UX Writer (localization) → UI Designer (if structural fixes)] → DS check |
| 13 | "Critique this Figma file" | Design [UI Designer (design-critique)] → DS check |
| 14 | "Build a clickable prototype of the new search" | Prototype [Design System Designer (ds-preflight) → build gate → Design Engineer or UX Designer → Design Engineer (feasibility-review)] → DS check |
| 15 | "Is this ready to ship?" | Validate [any missing checks → Design Lead (release-readiness) → go/no-go gate → UX Researcher (validation-reporting)] |
| 16 | "Hand off the profile redesign to engineering" | Deliver [UI Designer (handoff-spec) → Approved for Dev gate → Design Engineer (code-sync)] → DS check |
| 17 | "QA the build against the designs" | Deliver [Design Engineer (visual-qa)] |
| 18 | "How did the new dashboard perform after launch?" | Learn [UX Researcher (impact-reporting)] |
| 19 | "Set up an A/B test for the new pricing page" | Learn [UX Researcher (experiment-design)] |
| 20 | "Check this file for detached components and hardcoded colours" | DS check [Design System Designer (ds-linting)] |
| 21 | "Are Figma and code tokens in sync?" | DS work [Design System Designer (ds-governance → token-architecture, for proposals)] |
| 22 | "Redesign the dashboard and test it with users" | Define [UX Designer (prd-to-spec), if no spec] → Design [UI Designer → UX Writer → UI Designer] → DS check → Prototype → DS check → Validate |
| 23 | "What did we learn this quarter and what should we research next?" | Learn [UX Researcher (continuous-insights) → Design Lead (design-retro)] → Discover [UX Researcher (research-planning)] |
| 24 | "We need a date range picker in the library" | DS work [Design System Designer (component-design, library branch) → Design Engineer (code-sync, draft PR)] → DS check. Publishing goes to library owner review |
| 25 | "Are we using the right components on the account settings screens?" | DS check [Design System Designer (ds-linting, component usage)] → fixes [UI Designer], if any |
| 26 | "Add a dark mode" | DS work [Design System Designer (token-architecture → ds-governance for the release)] → Design Engineer (code-sync, draft PR). Publishing goes to library owner review |

## Output

An execution plan with:
- **Plan line** (shown to the designer): `Plan: Phase [Agent → Agent] → Phase [Agent] (DS check after X). Skipping Y: reason.`
- **Steps:** for each phase, the agents and skills in order, the deliverable question (word for word from the table above), any extra gates, and the context slice each agent needs.
- **Loops:** where a no-go, a design system FAIL or a Learn finding sends work back, and to which agent.

Write the plan into the decision log.

## Quality checklist

- [ ] Every phase and agent in the plan is justified by the request or by a missing input.
- [ ] Skipped phases and steps are named, with a reason.
- [ ] A Design System Designer check follows every visual output.
- [ ] Library gaps go to the Design System Designer, which climbs the reuse ladder before building a new component.
- [ ] No gate is planned before the UI Designer, the UX Writer or the Design System Designer; Design always delivers a Figma file, and Approved for Dev comes after the handoff spec.
- [ ] Prototype is in the plan only when the request asks for one or a later step needs one; it is never offered as a Design deliverable.
- [ ] Validate isn't skipped before Deliver for a new or changed flow.
- [ ] Each fix goes to the agent that owns it.
- [ ] The plan line is one line.
- [ ] The plan doesn't answer any gate; gates are asked later.

## References

Read from `references/`:
- `team-routing-rules.md`: team-specific overrides, for example "every flow change must pass Validate" or "the UX Writer reviews all copy, even small changes".
- `phase-definitions.md`: the team's own phase names, or the definition of done for each phase.
- `roles.md`: which humans back each role, if the team wants a person named next to each agent's output.
- Example requests from past runs, to sharpen the routing table.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
