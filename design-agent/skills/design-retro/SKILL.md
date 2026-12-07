---
name: design-retro
description: Use at the end of an initiative or a cycle, to run a design retrospective. Picks a retro format, cleans up the decision log, and turns learnings into reusable patterns and research nuggets for the insight repository. Used by the Design Lead (Learn).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Design retro

## Purpose

Help the team get better with every initiative: reflect on how the work went, keep the decision log trustworthy, and turn what was learned into patterns and nuggets that future work can reuse.

## When to use

- At the end of an initiative or after a release.
- At the end of a cycle (sprint, quarter).
- "Run a retro", "what did we learn?", "clean up the decision log".

## Inputs

- The Notion page: brief, decision log, insight repository, agent outputs.
- Outcome report and experiment readouts, if available.
- Team input (notes from a live retro, or answers collected by the designer).
- Connectors: **Notion** (required to read and update the log). Optional: **Figma** (FigJam retro board). If Notion is missing, say "Missing connector: Notion" and work from what's in the packet.

## Method

1. **Check connectors** and read the run's history.
2. **Choose a retro format** (table below) based on the goal and the team's mood.
3. **Prepare the board** (FigJam if chosen): the format's columns, prefilled with facts from the run (timeline of decisions, gates, loops, metrics).
4. **Collect input:** the agent cannot run a live session. Return a facilitation guide and prompts for the designer, or synthesise notes the designer provides.
5. **Cluster and prioritise** themes; pick 1–3 actions with owners and dates.
6. **Decision-log hygiene** (checklist below): propose fixes; the designer confirms them.
7. **Extract reusable patterns:** design solutions that worked and could apply elsewhere.
8. **Extract research nuggets:** atomic observations and insights worth keeping.
9. **Return** retro notes, the proposed decision-log updates and the new repository entries.

## Knowledge

### Retro formats

| Format | Columns | Best for |
| --- | --- | --- |
| Start / Stop / Continue | Start · Stop · Continue | Quick, action-focused |
| 4Ls | Liked · Learned · Lacked · Longed for | Learning-focused, balanced |
| Sailboat | Wind (helped) · Anchors (slowed) · Rocks (risks) · Island (goal) | Visual, forward-looking |
| Mad / Sad / Glad | Mad · Sad · Glad | Surfacing feelings after a hard project |
| Timeline | Events on a timeline with highs and lows | Long initiatives; reconstructing what happened |
| Workflow retro (this plugin) | Which gates helped · which agents' outputs were reused · where context was missing · where the design system blocked or helped | Improving the design-agent workflow itself |

Facilitation rules: blameless; facts before opinions; everyone contributes before discussion; end with few actions, each with an owner and a date.

### Decision-log hygiene

- Every gate answer is logged with who decided and when.
- Superseded decisions point to the entry that replaced them; no edits in place.
- Each decision has a rationale and evidence links; flag those that don't.
- Recommendations are not logged as decisions.
- Decisions that turned out wrong are annotated with what was learned (not deleted).
- Duplicates are merged by superseding.
- Open questions are either closed (with the answer) or moved to the next initiative.

### Reusable patterns

Pattern entry: **name** · problem it solves · context (when it applies, when not) · solution (components and tokens used, link to Figma) · evidence it works (metrics, test results) · related patterns · owner. Patterns that need a new component go to the Design Engineer (library gap) and the UI Designer as a proposal.

### Research nuggets

Atomic, reusable entries: one observation or insight, with source, date, segment, confidence and tags, so future teams find it by searching. Prefer behaviour and outcomes over opinions. Link to the original evidence.

## Output

- **Retro notes:** format used, what went well, what to improve, themes, actions (owner, date).
- **Updated decision log** (proposed changes for the designer to confirm).
- **Patterns** and **research nuggets** as insight repository entries.
- A FigJam board link if chosen.

## Quality checklist

- [ ] Actions are few, specific, owned and dated.
- [ ] The decision log has no in-place edits and no unlogged gates.
- [ ] Each pattern has evidence and a link to on-system designs.
- [ ] Each nugget has source, segment, confidence and tags.
- [ ] Blameless wording throughout.

## References

Read from `references/`:
- `retro-preferences.md`: the team's preferred formats and cadence.
- `pattern-library.md`: where reusable patterns are stored and their template.
- `insight-tags.md`: the tag taxonomy for nuggets.
- `decision-log-conventions.md`: ID format and who can decide what.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
