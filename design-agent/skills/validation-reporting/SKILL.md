---
name: validation-reporting
description: Use at the end of validation to write the validation report (summary, method, findings by severity, evidence, recommendations, decision), choosing quotes and clips as evidence and adapting the structure to a Notion page, FigJam board or Figma Slides deck. Used by the UX Researcher (Validate).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Validation reporting

## Purpose

Communicate validation results so stakeholders understand them in two minutes and can act on them, with evidence that makes findings believable and a clear record of the decision.

## When to use

At the end of every Validate phase, after the go/no-go gate, in the format the designer chose at the Validate deliverable gate. The Design Lead passes in the release-readiness recommendation and the designer's decision.

## Inputs

- Usability findings and metrics; accessibility score and issues; assistive-technology log; synthetic pre-test findings (labelled); release-readiness recommendation.
- The template: `${CLAUDE_PLUGIN_ROOT}/templates/validation-report.md`.
- The chosen format: Notion page, FigJam file or Figma Slides.
- Connectors: **Notion** (for Notion), **Figma** (for FigJam and Slides). If the needed connector is missing, say "Missing connector: <name>" and return the report as markdown.

## Method

1. **Check connectors** for the chosen format.
2. **Fill the template sections** in order: summary, method, findings by severity, evidence, recommendation, decision.
3. **Write the summary last** but put it first: the recommendation, the top 3 findings and the numbers that matter.
4. **Select evidence** with the rules below.
5. **Adapt to the format** (table below), using design system components and tokens for any visual layout (slides and boards).
6. **Fill the Decision section** with the designer's go/no-go decision from the packet. If the packet has no decision yet, write "Pending designer decision" and say so in the return.
7. **Link** the report from the Notion page's Validate section.

## Knowledge

### Report structure

1. **Summary:** recommendation (GO / NO-GO, pending decision), 3 key findings, key metrics (task success, SUS, WCAG score), what happens next.
2. **Method:** what was tested (prototype link and version), who (n participants, segments, assistive-technology users), how (moderated / unmoderated, remote / in-person), when, tasks, and what was synthetic (labelled, excluded from the gate).
3. **Findings by severity:** grouped 4 → 3 → 2 → 1; each with finding, frequency (n of N), task, evidence link, recommendation, owner.
4. **Evidence:** quotes, clips, screenshots, metric tables, accessibility issue list.
5. **Recommendations:** what to fix, by whom (agent), in what order; what to keep.
6. **Decision:** go / no-go, decided by, date, accepted risks, next steps.

### Choosing quotes and clips as evidence

- One or two pieces of evidence per severity 3–4 finding; one for important severity 2 findings.
- Choose evidence that is representative (it shows the common pattern), not the most dramatic.
- Short: quotes under about 25 words, clips under about 30 seconds, starting just before the problem.
- Show behaviour over opinion ("watched them click Back 3 times" beats "it's confusing").
- Anonymise: participant codes, blur faces and personal data in clips unless consent allows otherwise.
- Include counter-evidence when the finding is contested.
- Label synthetic evidence clearly; never mix it with real-user evidence.

### Adapting to the format

| Format | Structure | Tips |
| --- | --- | --- |
| Notion page | The six sections as headings; findings as a table or database; evidence as toggles with embeds | Best for the record of decisions and for linking from Jira |
| FigJam file | One column per severity; a sticky per finding with evidence screenshots; a summary frame top-left; a decision frame | Best for workshops and prioritising fixes together |
| Figma Slides | 1 title + summary slide; 1 method slide; 1 slide per severity 3–4 finding with evidence; 1 slide for minor findings; recommendation; decision | Best for stakeholder reviews; one message per slide; use the team's slide template and design system styles |

## Output

The validation report in the chosen format (Notion page, FigJam file or Figma Slides), following `templates/validation-report.md`, with the decision section left pending, linked from the Notion page.

## Quality checklist

- [ ] The summary fits on one screen and starts with the recommendation.
- [ ] Every severity 3–4 finding has evidence.
- [ ] Evidence is anonymised and representative.
- [ ] Synthetic results are labelled and excluded from the gate.
- [ ] The decision section shows the designer's decision (or "pending"), never the recommendation.
- [ ] The visual format uses design system components and tokens.

## References

Read from `references/`:
- `report-template.md`: the team's own report template (overrides the plugin template's order).
- `slides-template.md`: link to the Figma Slides template.
- `figjam-template.md`: link to the FigJam findings board template.
- `evidence-consent.md`: what clips and quotes may be shared, and with whom.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
