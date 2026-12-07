---
name: continuous-insights
description: Use to keep a live view of where users struggle after launch. Pulls feedback from tickets, sales calls, surveys, reviews and NPS, classifies friction, maps it to personas, scores it (frequency × severity × reach), flags anomalies against thresholds, and produces a friction dashboard and weekly digest. Used by the UX Researcher (Learn).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Continuous insights

## Purpose

Turn the constant stream of user feedback into a ranked, persona-aware view of friction, so the team sees problems early and knows which to fix first.

## When to use

- After a release, and on a weekly cadence.
- "Where are users struggling?", "weekly digest", "what are people complaining about?".
- When a metric moves unexpectedly.

## Inputs

- Feedback sources (via connectors or exports): support tickets, sales and success call notes, surveys, app store and public reviews, NPS comments, in-product feedback.
- Analytics (reach, segment sizes, funnels).
- Personas and segments; the insight repository; the friction taxonomy (from references).
- Connectors: **analytics**, **Jira** (bug and feedback tickets), **Notion** (repository). Optional: support, survey and review tools (from references). For each missing source, say "Missing connector: <name>. <source> not included", and continue with what's available.

## Method

1. **Check connectors** and list which sources are included this period.
2. **Collect** items from each source for the period; deduplicate; **anonymise** (remove names, emails, account IDs).
3. **Classify** each item with the friction taxonomy (type and journey stage).
4. **Map to personas or segments** using account attributes or behaviour (aggregated, not individual).
5. **Cluster** items into friction points (same problem, same place).
6. **Score** each friction point.
7. **Detect anomalies** against thresholds.
8. **Update the dashboard** (in the chosen format) and write the **weekly digest**.
9. **Add insight entries** for new or changed friction points (source type: real users or analytics; confidence by volume and source agreement).
10. **Hand off** the top friction points to the next Discover (through the Design Lead).

## Knowledge

### Source taxonomy

| Source | Signal | Bias to remember |
| --- | --- | --- |
| Support tickets | Concrete failures and confusion | Skews to blocking problems and to people who contact support |
| Sales and success calls | Missing capabilities, objections, buying friction | Skews to prospects and large accounts |
| Surveys | Attitudes at scale; structured comparisons | Wording and sampling bias |
| App store and public reviews | Strong emotions, release regressions | Extremes; small and self-selected |
| NPS comments | Drivers of loyalty and detraction | Score without the "why" is weak; read the comments |
| In-product feedback | Context-specific friction | Placement bias |
| Analytics | Behaviour at scale (drop-off, retries, errors) | Shows what, not why |

### Friction classification

**Type:** findability (can't find) · comprehension (don't understand) · interaction (can't operate) · error and recovery · performance (slow) · trust (worried, unsure) · value (doesn't do what I need) · accessibility · content (wrong or missing information) · bug.
**Journey stage:** discover · sign up and onboard · first use · core task · manage and settings · pay and billing · get help · leave.

### Mapping friction to personas

Use segment attributes (plan, tenure, platform, locale, usage level) to attach each item to a persona or segment; report friction per persona; flag friction concentrated in one persona (possible equity or accessibility issue).

### Friction score

**Friction score = Frequency × Severity × Reach**
- **Frequency:** items in the period, normalised per 1,000 active users (or a 1–5 band).
- **Severity:** 1 cosmetic · 2 minor (workaround) · 3 major (task delayed or support needed) · 4 critical (task failed, money or data at risk).
- **Reach:** share of active users exposed to the affected flow (0–1), from analytics.
Rank by score; show trend vs the previous period.

### Anomaly thresholds (defaults)

- Volume of a friction point more than 2× its 4-week average, or more than 3 standard deviations above it.
- A new friction point with severity 4.
- Sentiment (review rating or NPS) dropping by more than a set amount week over week.
- A funnel step's conversion dropping more than 10% relative after a release.
Any anomaly is flagged at the top of the digest with the likely cause (release, incident, campaign).

## Output

- **Live friction dashboard:** top friction points by score, trend, persona breakdown, journey stage heatmap, source mix, anomalies (in Notion, HTML or FigJam as chosen; HTML uses design system components and tokens).
- **Weekly digest:** anomalies · top 5 friction points (score, trend, personas, example quotes) · new this week · resolved · sources missing · recommended actions and research questions.
- Insight repository entries; handoff to Discover.

## Quality checklist

- [ ] Personal data removed.
- [ ] Every friction point has type, stage, persona, score and trend.
- [ ] Source biases noted; missing sources listed.
- [ ] Anomalies checked against thresholds.
- [ ] Insight entries have confidence and source type.

## References

Read from `references/`:
- `sources.md`: the feedback tools in use and how to access them.
- `friction-taxonomy.md`: the team's own categories (override the defaults).
- `thresholds.md`: anomaly thresholds and alerting rules.
- `segments.md`: persona and segment definitions.
- `metrics-catalogue.md`: definitions of active users and funnels.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
