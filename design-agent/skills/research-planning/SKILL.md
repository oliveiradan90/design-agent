---
name: research-planning
description: Use when a team needs to plan user research before designing. Frames research questions, picks methods with the method-selection matrix, sizes the sample, and writes the screener, interview guide and consent and data-retention plan. Used by the UX Researcher (Discover).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Research planning

## Purpose

Plan research that answers the decisions the team actually has to make, with the right method, the right people, and data handled lawfully.

## When to use

- A new problem space, feature or market with little evidence.
- The brief has high-risk assumptions with no evidence.
- Someone asks for interviews, a survey, a diary study or a screener.
- Learn surfaced friction nobody understands yet (from the UX Researcher's continuous insights).

## Inputs

- The request and the brief slice: problem, users, open questions, assumptions.
- Existing insights (so known answers are not researched again).
- Constraints: timeline, budget, markets, languages, recruiting channels.
- Connectors: **Notion** (insight repository, to check prior research). Optional: **analytics** (to size segments). If one is missing, say "Missing connector: <name>" and plan from what was provided.

## Method

1. **Check connectors** and read existing insights on the topic. List what is already known, with its confidence.
2. **Start from decisions.** Write the 1–3 product decisions this research must inform ("Should we build X?", "Which of A or B?").
3. **Frame research questions:** 3–7 questions, each open, neutral, answerable by research and linked to a decision. Separate research questions (what we want to learn) from interview questions (what we ask).
4. **Pick methods** with the matrix below. Combine at most two for one study, unless the timeline allows more.
5. **Define participants:** segments, inclusion and exclusion criteria, accessibility needs to include (at least one participant using assistive technology when the scope includes UI), locales.
6. **Size the sample** with the rules of thumb.
7. **Write the screener.**
8. **Write the interview guide** (or task list / survey).
9. **Plan consent and data handling** (GDPR checklist below and the team's policy from references).
10. **Plan synthesis:** how notes will be captured (one observation per note), who synthesises, and the date insights go into the repository.
11. **List decisions for the designer:** sample size, incentive, method trade-offs. Return them under "Decisions needed".

## Knowledge

### Framing research questions

- Good: "How do people decide when to switch to a new tool for this job?" Bad: "Would you use feature X?" (hypothetical, leading).
- Each question maps to a decision and an assumption from the brief.
- Prefer past behaviour ("Tell me about the last time…") over opinions and predictions.
- Separate *what* (behaviour), *why* (motivation) and *how much* (scale): each needs a different method.

### Method-selection matrix

| | **Attitudinal** (what people say) | **Behavioural** (what people do) |
| --- | --- | --- |
| **Generative** (find problems, explore) | In-depth interviews, focus groups, diary studies (self-report), card sorts (open) | Contextual inquiry, field observation, diary studies (with artefacts), analytics exploration |
| **Evaluative** (test a solution) | Surveys, desirability studies, concept tests, card sorts (closed) | Usability tests, tree tests, A/B tests, first-click tests, eye-tracking |

Also choose along:
- **Qualitative** (why, how) vs **quantitative** (how many, how much).
- **Context of use:** natural (field, analytics), scripted (usability test), decontextualised (interviews, surveys), none (desk research).
- Rule: early and uncertain → generative and qualitative. Choosing between options → evaluative. Sizing a known problem → quantitative.

### Sample-size rules of thumb

| Method | Typical sample |
| --- | --- |
| Generative interviews | 5–8 per distinct segment; stop at saturation (no new themes in the last 2–3 sessions) |
| Qualitative usability test | 5 per segment per round; plan 2–3 rounds instead of one big round |
| Diary study | 10–15 (expect about 20% drop-out) |
| Card sort (open) | 15–20 |
| Card sort (closed) / tree test | 30–50 per variant |
| First-click test | 30+ |
| Survey | ~100 per segment for rough proportions; about 385 for ±5% margin at 95% confidence on a large population |
| Benchmark usability (quantitative) | 20+ per segment |

### Screener

- 8–12 questions, behavioural first ("In the last 3 months, how often did you…?").
- Hide the study's purpose; avoid yes/no questions that are easy to game.
- Include disqualifiers (works in research or design, works for a competitor, took part recently).
- Quotas per segment, device, locale and accessibility needs.
- End with availability and consent to be contacted.

### Interview guide structure

1. **Intro (5 min):** thanks, purpose in plain words, consent and recording, "no right or wrong answers", they can stop at any time.
2. **Warm-up (5 min):** context about them and their role in the topic.
3. **Core (30–40 min):** story-based prompts ("Walk me through the last time…"), probes (why, how, what happened next, show me), critical incidents.
4. **Concept or task section (optional).**
5. **Wrap-up (5 min):** "Anything we didn't ask?", next steps, incentive.

Neutral probes: "Tell me more", "What did you expect?", "Why was that important?". Avoid "Don't you think…", "Would you…", "How much do you like…".

### Consent and data retention (GDPR baseline)

- **Lawful basis:** usually consent for research; record it with date and version of the consent form.
- **Informed consent:** who is collecting, purpose, what is recorded, who sees it, retention period, right to withdraw, contact.
- **Data minimisation:** collect only what the research questions need; no sensitive categories (health, beliefs, ethnicity and so on) unless essential and separately consented.
- **Pseudonymise** participant IDs in notes; keep the key separate with restricted access.
- **Retention:** define a period (for example delete raw recordings 6–12 months after the study); anonymised insights can be kept.
- **Access and storage:** approved tools only; data stays in approved regions; processors (recruiting and transcription vendors) covered by agreements.
- **Rights:** access, correction, deletion and withdrawal handled within the legal deadline.
- **Minors and vulnerable people:** extra safeguards; guardian consent where required.

## Output

A research plan, in the chosen deliverable format:
1. **Summary:** decisions to inform, research questions, method(s), timeline.
2. **Participants:** segments, criteria, quotas, sample size with rationale.
3. **Screener:** numbered questions with qualify / disqualify logic.
4. **Interview guide** (or task list or survey) with timings.
5. **Consent and data handling:** consent text, retention period, storage, access.
6. **Synthesis plan** and dates.
7. **Decisions needed** for the designer.

## Quality checklist

- [ ] Every research question links to a decision.
- [ ] Method choice is justified with the matrix.
- [ ] Sample size follows the rules of thumb, with the rationale stated.
- [ ] No leading or hypothetical questions in the guide.
- [ ] Assistive-technology users are included when UI is in scope.
- [ ] Consent, retention and storage are defined.
- [ ] Prior research was checked first.

## References

Read from `references/`:
- `research-ops.md`: recruiting channels, incentive policy, tools, scheduling.
- `consent-and-privacy.md`: the team's consent templates, retention periods and legal rules for each market (applied in step 9).
- `personas-and-segments.md`: segment definitions for quotas.
- `research-templates/`: the team's own plan, screener and guide templates (use their structure over the default).
- Domain regulation that limits who can be researched or what can be asked.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
