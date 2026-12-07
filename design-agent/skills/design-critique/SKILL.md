---
name: design-critique
description: Use when a design needs a structured review before it moves on. Critiques screens with Nielsen's 10 heuristics, Gestalt and visual hierarchy, consistency checks and trust patterns for high-stakes flows, and leaves feedback as observation, impact, suggestion and severity, as Figma comments ranked by severity. Used by the UI Designer (Design).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Design critique

## Purpose

Catch usability, hierarchy, consistency and trust problems before users or engineers do, with feedback that is specific, actionable and ranked by severity.

## When to use

- In the UI Designer's second Design pass, after the UX Writer's copy is in (self-critique before returning).
- "Critique this", "review this design", "what's wrong with this screen?".
- After fixes, to confirm issues are resolved.

## Inputs

- Figma links (screens and states); the brief (goals, users) and spec.
- Connectors: **Figma** (screenshots, metadata, comments). If Figma is missing, say "Missing connector: Figma" and critique from images or descriptions provided. If the Figma connector can't post comments, add the critique as an annotation frame next to each screen, or list it with node links in the Notion section, and say which method was used.

## Method

1. **Check connectors.** Get screenshots and structure of every frame in scope.
2. **Restate the goal** of each screen and its primary action, from the brief and spec.
3. **First impression (5-second test):** what stands out first, second, third? Does it match the priority of the content?
4. **Heuristic pass:** go through Nielsen's 10 heuristics.
5. **Visual pass:** Gestalt, hierarchy, alignment, spacing, contrast.
6. **Consistency pass:** internal (within the flow), external (platform conventions), design system (components, tokens, patterns).
7. **Trust pass** for high-stakes flows.
8. **Write each finding** in the feedback format, with a severity.
9. **Rank** by severity, then by reach (how many screens or users are affected).
10. **Post comments** on the Figma nodes (or use the fallback), and return the ranked list. The UI Designer fixes severity 3–4 before returning. Copy findings go to the UX Writer and flow findings go to the UX Designer, both through the Design Lead.

## Knowledge

### Nielsen's 10 usability heuristics

1. **Visibility of system status:** timely feedback for every action and state.
2. **Match between system and the real world:** users' language and concepts; natural order.
3. **User control and freedom:** clear exits, undo, cancel, back.
4. **Consistency and standards:** the same words and actions mean the same thing; platform conventions.
5. **Error prevention:** constraints, good defaults, confirmations for risky actions.
6. **Recognition rather than recall:** options visible; no memorising between screens.
7. **Flexibility and efficiency of use:** shortcuts and accelerators for experts without hurting novices.
8. **Aesthetic and minimalist design:** no irrelevant information competing with what matters.
9. **Help users recognise, diagnose and recover from errors:** plain language, precise problem, constructive solution.
10. **Help and documentation:** easy to find, task-focused, concise.

### Gestalt and visual hierarchy

- **Proximity:** related items close; unrelated items apart (spacing scale).
- **Similarity:** things that look alike are read as alike; different functions look different.
- **Common region:** containers group content.
- **Continuity and alignment:** a few strong alignment lines; consistent edges.
- **Figure/ground:** overlays, sheets and dialogs are clearly separated from the background.
- **Hierarchy levers:** size, weight, colour and contrast, position, whitespace. One clear focal point; a primary action that stands out; scanning pattern (F or Z) supported.

### Consistency checks

- Same component for the same job across the flow.
- Same terms for the same concept (glossary).
- Action placement consistent (primary action position).
- Icons with consistent meaning.
- Design system: no detached instances, no raw values, no off-scale spacing.

### Trust patterns for high-stakes flows (payments, personal data, actions that can't be undone)

- **Explain before asking:** why data is needed and how it's used, at the moment it's requested.
- **Show the full cost and consequences** before commitment; no hidden fees or surprises at the last step.
- **Review step** before irreversible actions, with a summary and edit links.
- **Explicit confirmation** naming the action and its effect; undo where possible; a grace period for destructive actions.
- **Clear status and receipts** afterwards (what happened, reference, what's next).
- **Security cues** where users expect them, never fake ones.
- **No dark patterns:** confirmshaming, pre-ticked consent, roach motel (easy in, hard out), disguised ads, forced continuity, hidden costs, misdirection.
- **Recovery:** how to get help, how to reverse, who to contact.

### Feedback format

Each finding:
- **Observation:** what is there (neutral, specific, with the node link).
- **Impact:** why it matters for the user or the goal (cite the heuristic or principle).
- **Suggestion:** a concrete change using existing design system components.
- **Severity:** 0–4.

### Severity scale (Nielsen)

| Severity | Meaning | Action |
| --- | --- | --- |
| 0 | Not a usability problem | — |
| 1 | Cosmetic | Fix if time allows |
| 2 | Minor | Low priority |
| 3 | Major | High priority; fix before moving on |
| 4 | Catastrophe | Must fix before release |

Severity weighs frequency, impact and persistence.

## Output

- **Figma comments** (or annotation frames, or a Notion list with node links) ranked by severity, in the feedback format.
- **Summary table:** #, screen, heuristic or principle, observation, impact, suggestion, severity, status (fixed / open).
- **Strengths:** 2–3 things that work well and should be kept.

## Quality checklist

- [ ] Every finding has observation, impact, suggestion and severity.
- [ ] Findings cite a heuristic or principle, not taste.
- [ ] Suggestions use existing design system components.
- [ ] High-stakes flows had the trust pass.
- [ ] Severity 3–4 findings are fixed, or listed as open with a reason.
- [ ] Comments are attached to the right nodes.

## References

Read from `references/`:
- `design-principles.md`: the team's own design principles (critique against them too).
- `platform-guidelines.md`: platform conventions to check external consistency.
- `high-stakes-flows.md`: which flows in the product count as high-stakes and any domain-specific trust requirements.
- `critique-rubric.md`: the team's rubric, if it has one.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
