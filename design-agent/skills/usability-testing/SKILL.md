---
name: usability-testing
description: Use when a design or prototype must be tested with real users. Writes the test plan, tasks and scenarios, chooses moderated or unmoderated, runs on Figma Make or coded prototypes, measures SUS, SEQ, task success and time on task, rates findings with Nielsen's 0–4 severity, plans recruiting and synthesises recordings. Used by the UX Researcher (Validate).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Usability testing

## Purpose

Find out whether real people can use the design to do what the brief says they need to do, and produce severity-ranked findings that drive the go/no-go gate. Only real-user results count toward the gate.

## When to use

- A prototype or build is ready and the brief has success criteria.
- "Test this with users", "usability test", "is this usable?".
- Re-testing after fixes from a no-go.

## Inputs

- The prototype URL (code or Figma Make) or the build; datasets per persona.
- Brief: users, success metrics; spec: key flows.
- Synthetic pre-test findings (to sharpen tasks; never as results).
- Session material, when tests have run: recordings, notes, task outcomes, questionnaire scores.
- Connectors: **Notion** (insights). Optional: the team's **testing platform** (from references), **Figma**. If one is missing, say "Missing connector: <name>". Plans and scripts can always be written; synthesis needs the session material.

## Method

1. **Check connectors.**
2. **Write test objectives** from the brief's success criteria and the riskiest assumptions.
3. **Choose moderated or unmoderated** with the table below.
4. **Write tasks and scenarios:** realistic, goal-based, no UI words; each task has a success criterion and an optimal path.
5. **Plan recruiting:** segments, sample (5 per segment per round for qualitative; 20+ for benchmarks), screener (from `research-planning`), at least one participant using assistive technology when the flow is new.
6. **Prepare the prototype:** the right dataset per participant segment, the entry point, a reset between sessions; check that it works on the participant's device type.
7. **Write the script** (format below), including SEQ after each task and SUS at the end.
8. **Pilot** with one person; fix task wording.
9. **Run sessions** (the team runs moderated sessions; this skill provides the script and note-taking template), or set up the unmoderated study on the testing platform.
10. **Synthesise:** per task, success, time, SEQ, errors and paths; per participant, SUS; observations clustered into findings.
11. **Rate severity** for each finding (Nielsen 0–4) and link evidence (timestamps, quotes).
12. **Return** the findings ranked by severity, the metrics, and insight entries (real users, with confidence).

## Knowledge

### Test plan

Objectives · research questions · method (moderated / unmoderated, remote / in-person) · participants and sample · tasks with success criteria · metrics · prototype and datasets · schedule · roles (moderator, note-taker, observers) · consent and recording · analysis plan.

### Tasks and scenarios

- Scenario gives context and motivation: "You've just moved and want your account to show your new address."
- No UI terms or hints in the wording; no step-by-step instructions.
- One goal per task; a clear end state for success.
- Order from easy to hard, or randomise when comparing.
- 5–8 tasks per 45–60 minute session.

### Moderated vs unmoderated

| | Moderated | Unmoderated |
| --- | --- | --- |
| Best for | Complex flows, early concepts, the "why", assistive-technology users | Simple tasks, larger samples, benchmarks, quick checks |
| Strength | Probing, adapting, observing nuance | Speed, scale, natural environment, lower cost |
| Weakness | Slower, moderator effects | No follow-up questions; quality varies |
| Sample | 5 per segment per round | 15–30+ |

### Running on Figma Make vs coded prototypes

- **Figma Make:** good for flow and concept tests; check that every path in the tasks is wired; data is limited; not reliable for screen-reader testing.
- **Coded:** realistic interactions, data and performance; supports assistive technology tests; use preview URLs with mock data; reset state between sessions.
- Both: test on the device type the persona uses; disable debug panels for participants.

### Metrics

- **Task success:** success / success with difficulty / failure (binary for benchmarks). Report rate and confidence interval for samples of 20+.
- **Time on task:** for successful attempts only; report the median (and geometric mean for small samples).
- **SEQ (Single Ease Question):** "Overall, how difficult or easy was this task?" 1 (very difficult) to 7 (very easy), after each task. Average is about 5.5; below 5 signals a problem.
- **SUS (System Usability Scale):** 10 statements, 1–5 agreement, alternating positive and negative. Score: odd items (score − 1), even items (5 − score), sum × 2.5 = 0–100. 68 is average; above 80 is good; below 50 is poor.
- **Errors and paths:** wrong turns, backtracks, help sought.

### Severity (Nielsen 0–4)

0 not a problem · 1 cosmetic · 2 minor · 3 major (high priority) · 4 catastrophe (must fix before release). Weigh **frequency** (how many participants), **impact** (can they recover?) and **persistence** (does it happen every time?). Task failure caused by the issue is at least 3.

### Script format

1. Welcome, consent, recording, think-aloud explanation ("We're testing the design, not you").
2. Background questions (2–3).
3. Tasks: scenario, success criterion (for the moderator), probes, SEQ.
4. Post-test: SUS, overall impressions, "What would you change?".
5. Thanks and incentive.

### Recruiting

Use the screener; recruit for behaviour, not demographics; include accessibility needs; over-recruit by about 20% for no-shows; avoid repeat participants within 6 months; incentive per policy.

### Synthesising recordings

One observation per note with timestamp → cluster by task and issue → count frequency → rate severity → pick 1–2 short clips or quotes as evidence for each severity 3–4 finding → anonymise.

## Output

1. **Test plan and script** (with screener reference).
2. **Findings ranked by severity:** #, finding, task, frequency (n of N), severity, evidence (timestamp or quote), recommendation, the agent to fix it (UI Designer, UX Writer, UX Designer or Design Engineer).
3. **Metrics:** task success, time on task, SEQ per task, SUS overall.
4. **Insight entries** (source: real users; confidence by frequency).
5. **Gate input:** count of open severity 3–4 findings.

## Quality checklist

- [ ] Tasks are scenario-based with no UI hints.
- [ ] Sample follows the rules; assistive-technology users included for new flows.
- [ ] SEQ after each task; SUS at the end.
- [ ] Each finding has frequency, severity and evidence.
- [ ] Synthetic results are not mixed into the findings.
- [ ] Participant data is anonymised.

## References

Read from `references/`:
- `testing-platform.md`: the tool used for moderated and unmoderated tests and how to set up studies.
- `recruiting.md`: panels, incentive policy, screener templates.
- `benchmarks.md`: the team's past SUS, SEQ and task success, for comparison.
- `consent-and-recording.md`: consent forms and recording policy.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
