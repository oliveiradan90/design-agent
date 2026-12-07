---
name: impact-reporting
description: Use after something ships, to report its outcome to stakeholders. Measures before and after against the brief's metrics using HEART and AARRR, states attribution caveats honestly, and writes an outcome report from the report template. Used by the UX Researcher (Learn).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Impact reporting

## Purpose

Tell stakeholders what changed because of the work, measured against what the brief promised, with honest caveats, so the team learns and earns trust.

## When to use

- After a release (typically 2–8 weeks after, once metrics stabilise).
- "How did it perform?", "outcome report", "did it work?".
- At quarter end, for a portfolio of releases.

## Inputs

- The brief: success metrics, guardrails, baselines, targets, time frames.
- Release facts: date, rollout, flags, experiments (from the Design Engineer, Deliver).
- Analytics data; experiment readouts; qualitative feedback (from `continuous-insights`).
- Connectors: **analytics** (required for numbers), **Notion** (brief). If analytics is missing, say "Missing connector: analytics" and produce the report structure with "data needed" placeholders and a list of queries for the analyst.

## Method

1. **Check connectors** and read the brief's metrics.
2. **Define windows:** a before window and an after window of equal length, avoiding launch spikes, holidays and incidents; note the rollout percentage.
3. **Pull metrics** for each brief metric and guardrail, before vs after; segment by the personas in the brief.
4. **Frame with HEART** (user experience) and **AARRR** (business funnel), using only metrics that apply.
5. **Compare against targets:** met / partly / not met.
6. **Attribution:** state the method used (experiment, holdout, difference-in-differences against an unaffected group, or before/after only) and the caveats.
7. **Add qualitative evidence:** what users say (from insights).
8. **Write the report** with the template below; lead with the outcome.
9. **Recommend next steps:** iterate, scale, roll back, research.
10. **Update the brief** with actuals and add insight entries.

## Knowledge

### HEART

Happiness (satisfaction, SUS, CSAT) · Engagement (frequency, depth) · Adoption (new users of the feature) · Retention (return over time) · Task success (completion, time, errors). Use Goals → Signals → Metrics from the brief.

### AARRR (pirate metrics)

| Stage | Question | Example metric shapes |
| --- | --- | --- |
| Acquisition | Do people find us? | Visits, sign-up starts by channel |
| Activation | Do they get first value? | % completing the key first action within N days |
| Retention | Do they come back? | Week-4 retention, churn |
| Referral | Do they bring others? | Invites sent, referral conversion |
| Revenue | Do they pay? | Conversion to paid, revenue per user |

### Before/after against the brief

| Metric | Baseline | Target | After | Change (abs / rel) | Target met? | Confidence |

Report absolute and relative changes, sample sizes and the confidence interval when available.

### Attribution caveats

- **Before/after alone** cannot separate the change from seasonality, marketing, pricing, incidents or other releases. Say so.
- Prefer, in order: randomised experiment → holdout → comparison with an unaffected group (difference-in-differences) → interrupted time series → plain before/after.
- Name the confounders you know of (campaigns, other launches, outages, seasonality).
- Correlation in segments is exploratory.
- Don't claim revenue impact without a causal method.

### Report template

1. **Headline:** one sentence: the outcome against the main target.
2. **What we shipped and why** (link to brief).
3. **Results:** the before/after table; charts with consistent scales.
4. **What users say:** 2–3 quotes or themes.
5. **Guardrails:** status.
6. **Attribution and caveats.**
7. **What we learned:** confirmed and refuted assumptions.
8. **Next steps** and owners.

## Output

An outcome report for stakeholders, in the chosen format (Notion page, FigJam, HTML or Figma Slides; visual formats use design system components and data-visualisation tokens), plus brief updates (actuals) and insight entries.

## Quality checklist

- [ ] Every brief metric is reported, including the misses.
- [ ] Windows are equal and avoid known distortions.
- [ ] The attribution method and caveats are explicit.
- [ ] Guardrails are reported.
- [ ] The headline matches the data.
- [ ] Next steps have owners.

## References

Read from `references/`:
- `metrics-catalogue.md`: metric definitions, sources and owners.
- `report-template.md`: the team's outcome report template.
- `analytics-access.md`: dashboards and queries to use.
- `calendar-of-events.md`: campaigns, seasonality and incidents that affect attribution.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
