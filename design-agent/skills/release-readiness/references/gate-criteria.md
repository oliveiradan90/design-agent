# Go/no-go gate criteria

The Design Lead reads this file (through `release-readiness`) to build its go/no-go recommendation. The designer
always makes the decision. Edit the criteria below to configure the gate for your team.

## Criteria (all must be met for a GO recommendation)

| # | Criterion | Met when |
| --- | --- | --- |
| 1 | Usability | No open findings of severity 3–4 (Nielsen 0–4 scale) from **real-user** tests |
| 2 | Accessibility | WCAG 2.2 AA passed with no blocking issues |
| 3 | Design system | `ds-preflight` passed (no blocking issues) |
| 4 | Brief | The brief's success criteria are met, or can only be measured after launch and have a measurement plan |

## Fixed rules (do not remove)

- Synthetic persona results never count toward the gate. Only real-user tests count for criterion 1.
- A criterion that cannot be evaluated is "not met".
- A risk counts as accepted only if the decision log shows the designer accepted that specific risk.

## Optional team additions

<!-- Examples: minimum SUS score, minimum task success rate, legal sign-off, performance budget met -->
- 
