---
name: experiment-design
description: Use when a design change should be tested with live traffic, or when a finished experiment needs reading. Writes the hypothesis, chooses A/B or holdout, sizes the sample from the minimum detectable effect, sets guardrail metrics, and reads results without peeking. Used by the UX Researcher (Learn).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Experiment design

## Purpose

Learn the causal effect of a design change with an experiment that is planned up front, big enough to detect what matters, protected by guardrails, and read honestly.

## When to use

- "Set up an A/B test", "should we test this?", "read the experiment results".
- When the impact of a change is uncertain and there is enough traffic.
- Not when traffic is too low (use qualitative methods), or for changes that are required regardless (legal, accessibility fixes).

## Inputs

- The change (variants), the brief's success metric and guardrails, baselines.
- Traffic and conversion data.
- The team's experimentation platform and rules (from references).
- Connectors: **analytics** (baselines, traffic, results). If missing, say "Missing connector: analytics. Sample size uses estimates provided by the designer", and ask for baselines under "Decisions needed".

## Method

### Plan

1. **Check connectors** and get baselines.
2. **Write the hypothesis** in the format below.
3. **Choose the design:** A/B(/n) or holdout (table below); the unit of randomisation (user, account, session); the population and exposure point.
4. **Choose metrics:** one primary metric, secondary metrics, guardrails.
5. **Set the minimum detectable effect (MDE)** that matters to the business, not the one you hope for.
6. **Calculate the sample size and duration** (formula and rules below).
7. **Pre-register:** hypothesis, metrics, MDE, sample size, duration, analysis method, stopping rules. Log it in the decision log before launch.
8. **QA:** check assignment and tracking work in each variant; a sample ratio mismatch check is planned.

### Read

9. **Wait for the planned sample and duration.** No peeking-based decisions (except guardrail safety stops).
10. **Check validity:** sample ratio mismatch (chi-square on the allocation), tracking breaks, novelty effects.
11. **Analyse** the primary metric with the pre-registered method: effect size, confidence interval, p-value (or posterior if Bayesian).
12. **Check guardrails and segments** (pre-registered segments only; others are exploratory).
13. **Recommend** ship / don't ship / iterate. The designer and product decide (return under "Decisions needed").

## Knowledge

### Hypothesis format

"**Because** we observed [evidence / insight ID], **we believe** that [change] for [population] **will** [increase/decrease] [primary metric] by at least [MDE]. **We'll know** when [metric] moves by [MDE] with [confidence] after [sample/duration], **without** [guardrails] getting worse by more than [tolerance]."

### A/B vs holdout

| Design | What it answers | Use when |
| --- | --- | --- |
| A/B(/n) | Which variant performs better, now | Comparing alternatives; each variant gets enough traffic |
| Holdout | The long-term, cumulative effect of a change or a set of changes | A change has shipped to most users; keep 5–10% without it to measure lasting impact |
| Staged rollout with control | Safety plus measurement | Risky changes; ramp 1% → 10% → 50% with guardrails |

Avoid more than one change per variant if you need to know what caused the effect.

### Minimum detectable effect and sample size

For a conversion metric (two-sided, α = 0.05, power 80%):
**n per variant ≈ 16 × p × (1 − p) ÷ δ²**
where p = baseline rate and δ = absolute MDE. Example: p = 0.10, δ = 0.01 (10% relative) → n ≈ 16 × 0.09 ÷ 0.0001 = 14,400 per variant.
- Duration = n × variants ÷ eligible daily traffic, rounded up to full weeks (at least 1, ideally 2 full weekly cycles).
- Smaller MDE → much larger sample (n scales with 1/δ²).
- If the duration is unrealistic, raise the MDE, choose a more sensitive metric, or don't run the experiment.

### Guardrail metrics

Metrics that must not get worse: error rates, support contacts, latency, unsubscribes or opt-outs, revenue per user, accessibility complaints, long-term retention. Set a tolerance and a safety stop rule for each.

### Reading results without peeking

- Peeking (checking significance repeatedly and stopping when p < 0.05) inflates false positives a lot.
- Decide at the pre-registered sample size. If you need early looks, use a sequential method planned in advance (for example alpha-spending or always-valid inference).
- Report effect sizes with confidence intervals, not only p-values.
- Correct for multiple comparisons when there are several variants or metrics.
- Watch for novelty and primacy effects; compare early and late weeks.
- No significant result ≠ no effect: report the interval and what it rules out.
- Exploratory segment findings are hypotheses for the next experiment.

## Output

**Experiment plan:** hypothesis · design (A/B or holdout, unit, allocation) · population and exposure · primary, secondary and guardrail metrics · baseline · MDE · sample size and duration with calculation · analysis method · stopping rules · QA checklist · owner.

**Readout:** validity checks (SRM, tracking) · primary result (effect, CI, p-value) · secondary and guardrails · segments (pre-registered vs exploratory) · interpretation · recommendation (ship / don't / iterate) · learnings for the insight repository.

## Quality checklist

- [ ] Hypothesis is evidence-based and pre-registered before launch.
- [ ] One primary metric; guardrails with tolerances.
- [ ] Sample size calculated from a business-relevant MDE.
- [ ] Duration covers full weekly cycles.
- [ ] No decision from peeking; SRM checked.
- [ ] Results reported with confidence intervals.

## References

Read from `references/`:
- `experimentation-platform.md`: the tool, how to set up flags and assignment.
- `experiment-policy.md`: who can approve, standard α and power, stopping rules.
- `metrics-catalogue.md`: metric definitions and baselines.
- `guardrails.md`: the standard guardrail set.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
