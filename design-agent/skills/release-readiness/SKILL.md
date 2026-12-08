---
name: release-readiness
description: Use when deciding whether a design is ready to go to delivery. Weighs the validation findings against the go/no-go criteria and the brief, decides which agent owns each fix (UI Designer, UX Writer, UX Designer or Design Engineer), and returns a go/no-go recommendation with reasons. The designer makes the decision; the gate re-runs after fixes. Used by the Design Lead (Validate).
user-invocable: false
metadata:
  version: "0.3.0"
---

# Release readiness

## Purpose

Turn the evidence into a clear, reasoned **recommendation** for the go/no-go gate. The designer decides. If the answer is no-go, route each fix to the right agent and re-run the gate until it passes.

## When to use

- In the Validate phase, after the UX Researcher, UX Designer and Design Engineer have returned their gate inputs, with the Design System Designer's latest design system check. The Design Lead runs this in the main conversation, because only the Lead sees every agent's evidence.
- After a fix loop, to re-run the gate.
- "Is this ready to ship?", "can we hand this off?".

## Inputs

- Usability findings (real users only) with severity.
- Accessibility audit result and blocking issues; assistive-technology walkthrough issues.
- Design system preflight result (latest).
- Brief success criteria and the evidence against each.
- Synthetic results (for context only; excluded from the gate).
- Gate criteria from `references/gate-criteria.md` (or the defaults).
- Accepted risks from the decision log.
- Connectors: **Notion** (brief, decision log). If missing, say "Missing connector: Notion" and work from the packet.

## Method

1. **Load the gate criteria** from references; if absent, use the defaults below and say so.
2. **Collect the evidence** for each criterion. Exclude all synthetic results from the usability criterion.
3. **Evaluate each criterion:** met / not met / not measurable, with the evidence.
4. **Weigh open findings against the brief:** does each open finding block a success criterion or a core task? Note accepted risks from the decision log.
5. **Recommend GO** only if every criterion is met (or the designer previously accepted the specific risk). Otherwise **NO-GO**.
6. **For NO-GO, route each fix:**
   - Layout, visual hierarchy, component choice, missing states → **UI Designer**.
   - Wording, error messages, labels, alt text, locale overflow → **UX Writer**.
   - Flow logic, IA, navigation, interaction, spec gaps; Figma Make prototype issues → **UX Designer**.
   - Code, DOM and ARIA, performance, data, code prototype or build bugs → **Design Engineer**.
   - Library-level problems (a component or token is itself at fault, or missing) → **Design System Designer**, as a library gap; the designer decides at the library-gap gate whether it gets a new or fixed component, a workaround from the UI Designer, or goes to the backlog.
7. **Define the re-run:** which checks must run again (only the affected ones, plus preflight if visuals changed).
8. **Return** the recommendation, reasons per criterion, the fix routing and the re-run plan, flagged clearly as a recommendation for the designer.

## Knowledge

### Default gate criteria (configurable in references)

| # | Criterion | Met when |
| --- | --- | --- |
| 1 | Usability | No open findings of severity 3–4 from **real-user** tests |
| 2 | Accessibility | WCAG 2.2 AA passed with no blocking issues |
| 3 | Design system | Preflight passed (no blocking issues) |
| 4 | Brief | The brief's success criteria are met (or measurable only after launch, with a measurement plan) |

Rules:
- **Synthetic persona results never count toward the gate.** If no real-user test has run, criterion 1 is "not met: no real-user evidence".
- A criterion that cannot be evaluated is "not met", never assumed.
- A risk is "accepted" only if the decision log shows the designer accepted that specific risk.

### Weighing findings against the brief

- Does the finding block a core task in the brief? → it weighs more.
- How many users or which segment? A severity-3 issue affecting a primary segment outweighs one affecting an edge case.
- Is it reversible after launch (copy tweak) or costly (structure change)?
- Is there a guardrail metric at risk?

### Recommendation wording

- "Recommendation: GO. All four criteria met. Two severity-2 findings remain open and are listed for the backlog."
- "Recommendation: NO-GO. Criterion 1 not met (2 severity-3 findings, real users), criterion 2 not met (1 blocking contrast issue). Fixes: 2 to the UI Designer, 1 to the Design Engineer. Re-run: usability task 3 and accessibility check on the error state."
- Always end with: "This is a recommendation. The designer decides."

### Re-running the gate

- Re-test only what changed and what it could affect.
- Usability re-tests can be small (3–5 participants on the affected tasks).
- Always re-run preflight after visual changes and the accessibility check on changed states.
- Keep the history: each gate run is a decision-log entry with date, recommendation and the designer's decision.

## Output

```
Recommendation: GO | NO-GO (for the designer to decide)
Criteria:
 1 Usability (real users): met / not met: evidence
 2 WCAG 2.2 AA: met / not met: evidence
 3 Design system preflight: met / not met: evidence
 4 Brief success criteria: met / not met / after launch: evidence
Accepted risks: [from decision log]
Fix routing (if NO-GO): [finding → UI Designer | UX Writer | UX Designer | Design Engineer | Design System Designer]
Re-run plan: [checks to repeat]
Excluded from gate: synthetic results (n findings, listed for context)
```

## Quality checklist

- [ ] Every criterion was evaluated with evidence.
- [ ] Synthetic results were excluded from the gate.
- [ ] "Not measurable" is never treated as met.
- [ ] Every no-go fix has an owner agent (UI Designer, UX Writer, UX Designer, Design Engineer or Design System Designer).
- [ ] The re-run plan is specific.
- [ ] It is clearly stated that the designer decides.

## References

Read from `references/`:
- `gate-criteria.md`: the team's go/no-go criteria (overrides the defaults).
- `risk-acceptance.md`: who may accept which risks.
- `release-process.md`: what happens after go (handoff, release train).

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
