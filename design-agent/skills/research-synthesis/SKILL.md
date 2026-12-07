---
name: research-synthesis
description: Use when there are interview transcripts, notes, survey answers, support tickets or test recordings to make sense of. Runs thematic analysis and affinity mapping, writes atomic insights and JTBD, rates evidence strength and checks for bias. Used by the UX Researcher (Discover).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Research synthesis

## Purpose

Turn raw research into a small number of trustworthy, traceable insights that the team can act on, each with an honest confidence level.

## When to use

- After interviews, diary studies, field visits or open-ended surveys.
- When a pile of tickets, reviews or call notes needs to become themes.
- Before Define, to feed the brief.

## Inputs

- Raw material: transcripts, notes, recordings' notes, survey exports, ticket exports.
- The research plan (research questions and decisions).
- Existing insight repository entries on the topic.
- Connectors: **Notion** (insight repository). Optional: **Figma** (FigJam for affinity boards). If one is missing, say "Missing connector: <name>" and deliver in markdown.

## Method

1. **Check connectors** and load the research questions.
2. **Anonymise** every input: replace names, emails, IDs and any identifying detail with participant codes (P1, P2…).
3. **Extract observations:** one observation per note: what was said or done, participant code, source, timestamp. Quotes stay verbatim.
4. **Affinity map:** cluster observations bottom-up (do not start from the research questions). Name clusters with full sentences that say something ("People re-check totals because they don't trust the first number"), not topic labels ("Totals").
5. **Thematic analysis:** review clusters into themes; merge, split, discard. Check each theme against the data again.
6. **Write atomic insights:** observation → insight → recommendation, linked.
7. **Extract JTBD** for the main jobs.
8. **Rate evidence strength** for each insight.
9. **Run the bias checks** and note any weaknesses.
10. **Answer the research questions** one by one: answered / partly / not answered.
11. **Compare with existing insights:** reinforce, contradict or add. Contradictions are reported explicitly.
12. **Prepare context updates** for the insight repository.

## Knowledge

### Thematic analysis (six phases)

1. Familiarise: read everything once without coding.
2. Code: tag meaningful segments with short descriptive codes.
3. Search for themes: group codes into candidate themes.
4. Review themes: check against the coded data and the whole dataset.
5. Define and name themes: one sentence that says what the theme means.
6. Report: theme, explanation, supporting quotes, prevalence (n of N participants).

### Affinity mapping rules

- One observation per note, in the participant's words or a neutral paraphrase.
- Group by similarity of meaning, not by question or by participant.
- Name groups after grouping. Groups of 2–8 notes; split larger groups.
- Keep outliers visible; they are often the most interesting signal.

### Atomic research

| Unit | Definition | Example shape |
| --- | --- | --- |
| Observation (nugget) | A fact: what someone said or did, with source | "P4 exported the list to a spreadsheet to compare options (session 4, 12:30)" |
| Insight | An interpretation backed by several observations | "People leave the product to compare options because side-by-side comparison is missing" |
| Recommendation | An action that follows from an insight | "Explore an in-product comparison view; test with tasks 2 and 3" |

Each insight links to its observations; each recommendation links to its insights.

### Jobs to be done

- Job statement: **"When [situation], I want to [motivation], so I can [expected outcome]."**
- Capture functional, emotional and social dimensions.
- Note the current solution ("hired" today), its workarounds, and the forces: push of the situation, pull of the new solution, anxiety about switching, habit of the present.
- Jobs are solution-free: no feature names in the job statement.

### Evidence strength

| Confidence | Criteria |
| --- | --- |
| High | Seen in several independent real sources or methods (for example interviews and analytics); most participants in the segment; behaviour observed, not only reported |
| Medium | One solid real source with several participants; or reported behaviour consistent across participants |
| Low | One or two participants; opinion or prediction only; a single weak source; or synthetic results only |

Always state prevalence as "n of N" and the source type (real users, analytics, desk research, synthetic).

### Bias checks

- **Leading questions:** re-read the guide and the transcript prompts; discount answers to leading or hypothetical prompts.
- **Confirmation bias:** for each insight, actively search for disconfirming observations and report them.
- **Sampling bias:** who is missing from the sample (segments, locales, assistive-technology users)?
- **Recency and vividness:** a striking quote is not prevalence; count it.
- **Interviewer effects:** did the interviewer suggest a solution or reveal what the team hopes for?
- **Over-generalisation:** insights are scoped to the segment studied.

## Output

An insights report:
1. **Summary:** the top 3–5 insights, one line each, with confidence.
2. **Research questions:** answered / partly / not, with a pointer to the evidence.
3. **Themes:** name, explanation, prevalence (n of N), 2–3 verbatim quotes (anonymised), confidence.
4. **Jobs to be done.**
5. **Contradictions and surprises.**
6. **Limitations and bias notes.**
7. **Recommendations**, linked to insights.
8. **Atomic entries** for the insight repository (observation / insight / recommendation, with links).
Affinity board in FigJam when that is the chosen format.

## Quality checklist

- [ ] All personal data anonymised.
- [ ] Each insight cites observations and prevalence.
- [ ] Confidence is rated with the criteria above.
- [ ] Disconfirming evidence was searched for and reported.
- [ ] Theme names are sentences, not topics.
- [ ] Synthetic material, if any, is tagged and capped at low confidence.

## References

Read from `references/`:
- `personas-and-segments.md` and `jtbd.md`: existing personas and jobs to map insights to.
- `insight-taxonomy.md`: the team's tags (product areas, journey stages).
- `repository-conventions.md`: how insights are stored and named.
- Domain glossary, so participant language is interpreted correctly.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
