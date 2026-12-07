---
name: brief-builder
description: Use when a request or a set of insights needs to become an agreed design brief. Writes the problem statement and How Might We questions, maps assumptions, sets success metrics (HEART, North Star, guardrails), lists constraints and a RACI, and records open questions. Used by the UX Designer (Define).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Brief builder

## Purpose

Create the single source of truth for what the team is solving, for whom, why it matters, how success will be measured and what limits the solution. Every other agent works from this brief.

## When to use

- At the start of any new initiative, or when there is no agreed brief.
- After Discover, to turn the UX Researcher's insights into a problem statement.
- When scope, metrics or constraints change: update the brief and log the change.

## Inputs

- The request or PRD; insights and JTBD from Discover; existing brief, if any.
- Business goals or OKRs; known constraints.
- Connectors: **Notion** (brief and decision log). Optional: **analytics** (baselines). If one is missing, say "Missing connector: <name>". Metrics without baselines get marked "baseline needed".

## Method

1. **Check connectors** and read the current brief and insights.
2. **Write the problem statement**: user, need, insight, impact.
3. **Reframe as 1–3 How Might We questions**: not too broad, not solution-shaped.
4. **Map assumptions** on the 2×2 (importance × evidence) and pick the riskiest to test.
5. **Set success metrics**: the North Star contribution, HEART signals and metrics, guardrails, targets and baselines.
6. **List constraints**: technical, legal and regulatory, brand, accessibility, platforms, markets and locales, time and budget, dependencies.
7. **Define scope**: in, out, and later.
8. **Write the RACI.**
9. **List open questions** with owner and due date.
10. **Return decisions needed**: scope approval, metric choice, any trade-off. The designer agrees the brief; it is never "agreed" by the agent.

## Knowledge

### Problem statement

Template: **"[User/segment] needs a way to [need/job] because [insight]. Today [current situation/workaround], which leads to [impact on user and business]."**

Rules: no solution in the statement; one primary user; evidence cited; impact measurable.

### How Might We

- Built from the insight: "How might we [verb] [user] [outcome] [constraint]?"
- Test the scope: too broad ("HMW make it better?") → narrow it; too narrow ("HMW add a button that…?") → it's a solution, widen it.
- Write 3–5 variants (amplify the good, remove the bad, explore the opposite, question an assumption, change the status quo), then keep 1–3.

### Assumption mapping

- List assumptions by type: **desirability** (users want it), **viability** (it works for the business), **feasibility** (we can build it), **usability** (people can use it), and **ethical or legal** (we should do it).
- Plot on two axes: **importance** (if wrong, does the idea fail?) × **evidence** (do we have proof?).
- Important + little evidence = **test first**. Write each as: "We believe… We'll know we're right when…".

### Success metrics

**North Star:** the one metric that best captures the value users get (for example "weekly active teams completing a core job"). The brief states how this work contributes to it.

**HEART framework** (Goals → Signals → Metrics for each dimension that applies):

| Dimension | Meaning | Example metric shapes |
| --- | --- | --- |
| Happiness | Attitude, satisfaction | SUS, CSAT, NPS comments on the flow |
| Engagement | Depth or frequency of use | Actions per session, weekly use of the feature |
| Adoption | New users of a feature | % of eligible users who try it within 30 days |
| Retention | Users coming back | % still using it after 4 or 8 weeks |
| Task success | Efficiency, effectiveness, errors | Completion rate, time on task, error rate |

**Guardrails:** metrics that must not get worse (for example support contacts, error rate, performance, opt-out rate, accessibility conformance).

Every metric gets: definition, source, baseline, target, time frame, owner.

### Constraints checklist

Technical (platforms, stack limits, APIs, performance budgets) · Legal and regulatory (from references) · Accessibility (WCAG 2.2 AA minimum) · Brand and voice · Design system (existing components first) · Markets, languages, locales · Data and privacy · Time, budget, team capacity · Dependencies on other teams.

### RACI

| Role | Meaning |
| --- | --- |
| Responsible | Does the work |
| Accountable | One person who owns the outcome and signs off |
| Consulted | Gives input before decisions (two-way) |
| Informed | Kept up to date (one-way) |

One A per deliverable. Name people or roles, never "the team".

## Output

A design brief, in the chosen format, with these sections: Problem statement · HMW · Users and segments (with JTBD) · Goals and success metrics (North Star contribution, HEART table, guardrails, baselines, targets) · Scope (in, out, later) · Constraints · Assumptions (2×2, riskiest first, with test plan) · RACI · Open questions (owner, date) · Status (Draft until the designer agrees it).

## Quality checklist

- [ ] The problem statement contains no solution and cites evidence.
- [ ] Every metric has a definition, source, baseline (or "baseline needed"), target and owner.
- [ ] At least one guardrail.
- [ ] The riskiest assumptions have a test plan.
- [ ] Exactly one Accountable.
- [ ] Out-of-scope is explicit.
- [ ] Status is Draft until the designer agrees it.

## References

Read from `references/`:
- `metrics-catalogue.md`: the team's metric definitions, the North Star and standard guardrails.
- `okrs.md`: current objectives to tie the brief to.
- `legal-and-regulatory.md`: constraints that apply in each market.
- `brief-template.md`: the team's brief format (overrides the default section order).
- `team-roles.md`: names for the RACI.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
