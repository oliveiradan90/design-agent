---
name: synthetic-persona-testing
description: Use when the team wants a fast, cheap friction scan before testing with real users. Builds synthetic personas from real anonymised data and runs each one through a live interface or prototype in a browser with think-aloud, logging task success and confusion points. Used by the UX Researcher in Discover (live product) and Validate (prototype pre-test). Results are hypotheses, never evidence.
user-invocable: false
metadata:
  version: "0.2.0"
---

# Synthetic persona testing

## Purpose

Find likely friction early and sharpen real research and tests, by running data-grounded synthetic personas through the real interface. The results are **hypotheses to test with real users, never evidence**, and they never count toward a validation gate.

## When to use

- **Discover use:** scan the live product for friction before planning research, to focus the research questions.
- **Validate use:** pre-test a prototype or the current interface before the real usability test, to sharpen tasks and catch obvious issues cheaply, and compare the results with past real-user tests to check how reliable synthetic results are for this team.

Never use it to replace a real-user test, or as the only input to a go/no-go.

## Inputs

- The interface: a live URL or a prototype URL (and test credentials if needed).
- Tasks: from the research plan (Discover) or the test plan (Validate).
- Real, anonymised data for persona building: analytics segments, research repository insights, support ticket themes.
- Validate use: past real-user test results on similar tasks.
- Connectors: a **browser automation tool** (for example the Playwright connector) is required. Optional: **analytics**, **Notion** (insights). If the browser tool is missing, say "Missing connector: browser automation (Playwright). Cannot run personas through the interface", and offer a heuristic walkthrough from screenshots instead, clearly labelled.

## Method

1. **Check connectors.**
2. **Build 3–6 personas from real data only.** Each one is grounded in a segment that appears in analytics, the research repository or tickets. Cite the source for every trait. No invented demographics.
3. **Give each persona traits:** goal and task, domain knowledge (novice, intermediate, expert), digital confidence, device and viewport, locale and language, accessibility needs (for example screen magnification, keyboard only, low vision, cognitive load sensitivity), time pressure, emotional state, prior experience with the product.
4. **Write the tasks** as scenarios without UI words ("You've moved and want the product to use your new address", not "Click Settings > Address").
5. **Run each persona in the browser:** set the viewport and locale, set reduced motion, zoom or keyboard-only to match the persona's needs, then attempt each task. Think aloud at every step in the persona's voice: what I see, what I expect, what I'll do, why. Act only on what is visible on screen. No knowledge of the DOM, URLs or hidden elements beyond what the persona would have.
6. **Log every step:** screen, action, expectation, result, confusion (yes/no + why), backtracks, time or step count.
7. **Score each task:** success, success with difficulty, failure, abandoned; number of steps vs the optimal path.
8. **Cluster confusion points** across personas into friction points; rate a provisional severity (0–4).
9. **Write hypotheses**: one per friction point: "We believe <persona segment> will <struggle> at <step> because <reason>. We'll know this is true if real users <observable signal>."
10. **Validate use only: reliability check.** Compare with past real-user results on similar tasks: issues found by both, found only by synthetic (possible false positives), found only by real users (blind spots). Report the overlap rate and what it means for trusting synthetic pre-tests.
11. **Tag everything** `Source type: synthetic`, confidence low.

## Knowledge

### Discover use vs Validate use

| | Discover | Validate |
| --- | --- | --- |
| Interface | Live product | Prototype or current interface |
| Tasks from | Research plan or brief | Usability test plan |
| Goal | Focus research questions; find where to look | Sharpen the real test; catch obvious issues before participants do |
| Output feeds | research-planning, research-synthesis (as hypotheses) | usability-testing (task wording, probes), fixes for obvious issues (routed by the Design Lead to the owning agent) |
| Extra step | — | Reliability check against past real-user tests |
| Counts toward the gate? | — | **Never** |

### Grounding rules

- Every persona trait cites a real source (segment ID, insight ID, ticket theme).
- Use distributions, not stereotypes: "40% of sessions are on small mobile viewports" → one persona on a 360 px viewport.
- Include at least one persona with an accessibility need and one novice.
- Include at least one non-default locale when the product serves several markets.
- Never use real personal data; personas are composites.

### Think-aloud protocol

- Speak at every step: "I'm looking for…", "I expected…", "I'm not sure whether…".
- Note hesitation, re-reading and guessing explicitly.
- Never use information the persona would not have.
- Stop a task after 3 failed attempts at the same step, or once the step count is twice the optimal path. Mark it as a failure.

### Known limits

- Synthetic personas over-perform on reading and under-perform on real-world distraction, motivation and emotion.
- They don't find trust, value or desirability problems reliably.
- They are useful for findability, labelling, flow logic, error recovery, layout at viewports and locales, and obvious accessibility blockers.

## Output

1. **Personas:** traits, each with its source.
2. **Per persona:** task results table (task, outcome, steps vs optimal, confusion points) and the think-aloud log.
3. **Friction points** clustered across personas, with provisional severity and the personas affected.
4. **Hypotheses to test with real users**, in the format above.
5. **Validate use:** reliability check (overlap with real-user findings) and suggested changes to the real test plan.
6. A banner at the top of every output: "Synthetic results: hypotheses, not evidence."

## Quality checklist

- [ ] Every persona trait cites real anonymised data.
- [ ] Includes accessibility needs, a novice and the relevant locales.
- [ ] Personas only used what was visible.
- [ ] Every friction point becomes a testable hypothesis.
- [ ] Everything is tagged synthetic, confidence low; nothing counts toward the gate.
- [ ] Validate use includes the reliability check.

## References

Read from `references/`:
- `segments.md`: analytics segment definitions and their sizes.
- `personas-and-jtbd.md`: the team's real personas to ground synthetic ones.
- `support-themes.md`: recurring ticket themes.
- `test-accounts.md`: how to get test credentials for the live product and prototypes (never real customer accounts).
- `past-test-results/`: real-user results for the reliability check.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
