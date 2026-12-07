---
name: opportunity-prioritization
description: Use when there are several problems, opportunities or ideas and the team must choose what to do first. Builds an Opportunity Solution Tree, scores with RICE and Kano, plots impact × effort and ties each opportunity to OKRs. Used by the UX Designer (Define).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Opportunity prioritization

## Purpose

Make prioritisation transparent and evidence-based, so the team works on the opportunities most likely to move the outcome, and everyone can see why.

## When to use

- "Which of these should we do first?", "score this backlog", "where should we focus?".
- After Discover, when insights reveal several opportunities.
- Before planning a quarter.

## Inputs

- The desired outcome (from the brief or OKRs).
- Opportunities: user needs, pain points or desires (from insights), and candidate solutions if any.
- Data for scoring: reach (analytics), evidence (insights), effort estimates (engineering, if available).
- Connectors: **Notion** (insights, brief). Optional: **analytics** (reach), **Jira** (effort history). If one is missing, say "Missing connector: <name>", mark the affected scores "estimated" and lower the confidence.

## Method

1. **Check connectors.**
2. **Anchor on one outcome** from the brief or an OKR.
3. **Build the Opportunity Solution Tree:** outcome → opportunities (needs and pains, phrased from the user's view) → solutions → assumption tests.
4. **Clean the opportunities:** merge duplicates, split compound ones, make sure each is a problem, not a feature.
5. **Score with RICE.**
6. **Classify with Kano** (when there are candidate features).
7. **Plot impact × effort.**
8. **Tie to OKRs:** each opportunity names the key result it moves; ones that move none are flagged.
9. **Rank:** RICE score, adjusted by Kano (must-be items first if missing) and OKR fit. Explain every adjustment.
10. **Return decisions needed:** the designer (with product) confirms the ranking.

## Knowledge

### Opportunity Solution Tree

```
Desired outcome (one, measurable)
├── Opportunity (user need / pain / desire)
│   ├── Sub-opportunity
│   │   ├── Solution A → assumption tests
│   │   └── Solution B → assumption tests
│   └── …
└── Opportunity …
```

Rules: opportunities come from research, not from the backlog; compare several solutions per opportunity; test assumptions, not whole ideas; work one target opportunity at a time.

### RICE

**Score = (Reach × Impact × Confidence) ÷ Effort**

| Factor | Scale |
| --- | --- |
| Reach | People or events affected per time period (for example users per quarter), from data |
| Impact | 3 = massive, 2 = high, 1 = medium, 0.5 = low, 0.25 = minimal (on the target outcome) |
| Confidence | 100% = strong evidence, 80% = medium, 50% = low; below 50% = go back to research |
| Effort | Person-months (or person-weeks) across design, engineering, QA |

### Kano model

| Category | If present | If absent | Priority note |
| --- | --- | --- | --- |
| Must-be (basic) | Not noticed | Strong dissatisfaction | Fix first if missing |
| Performance (one-dimensional) | More is better | Dissatisfaction | Invest in proportion |
| Attractive (delighter) | Delight | No dissatisfaction | Differentiation; few at a time |
| Indifferent | No effect | No effect | Don't build |
| Reverse | Dissatisfaction | Satisfaction | Don't build, or make optional |

Classify with the Kano questionnaire (functional and dysfunctional question pair) when there is data; otherwise mark it "estimated".

### Impact × effort map

| | Low effort | High effort |
| --- | --- | --- |
| **High impact** | Quick wins: do now | Big bets: plan and de-risk |
| **Low impact** | Fill-ins: when there's capacity | Money pits: avoid |

### Tying to OKRs

Each opportunity: Objective → Key result it moves → expected direction and size → leading indicator. No link = question whether it belongs in this cycle.

## Output

1. **Opportunity Solution Tree** (diagram or nested list).
2. **Scoring table:** opportunity, reach, impact, confidence, effort, RICE, Kano class, OKR link, rank, notes.
3. **Impact × effort map** with every opportunity placed.
4. **Ranked list** with a one-line rationale each, and the top 1–3 recommended.
5. **Decisions needed:** confirm ranking and the target opportunity.

## Quality checklist

- [ ] One outcome anchors the tree.
- [ ] Opportunities are user problems, not features.
- [ ] Reach uses data where it exists; estimates are labelled.
- [ ] Low confidence items are sent to research, not ranked high.
- [ ] Every rank adjustment is explained.
- [ ] Every opportunity names an OKR, or is flagged.

## References

Read from `references/`:
- `okrs.md`: current objectives and key results.
- `prioritization-policy.md`: the team's scoring scales, weightings or framework preferences.
- `capacity.md`: team capacity for effort estimates.
- `metrics-catalogue.md`: definitions used for reach.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
