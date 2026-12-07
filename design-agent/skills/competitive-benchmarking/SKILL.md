---
name: competitive-benchmarking
description: Use when the team wants to know how other products solve a problem. Runs teardowns of real competitor screens and flows found through the Mobbin connector, scores them against NN/g and Baymard heuristics, saves evidence to a shared Mobbin collection with comments, and tracks competitor changes. Used by the UX Researcher (Discover).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Competitive benchmarking

## Purpose

Learn from how others already solve the problem, with real screens as evidence, so the team adopts proven patterns, avoids known friction and spots gaps worth owning.

## When to use

- "What are competitors doing for X?", "show me examples of Y", "teardown of Z".
- Before Define and Design on a new flow.
- On a regular cadence, to track what changed.

## Inputs

- The flow or problem to benchmark and the brief slice (users, goals).
- Competitor list (from references or the request); adjacent products that solve the same job.
- Platforms in scope (iOS, Android, web).
- Connectors: **Mobbin** (required for real screens). Optional: **Figma** (FigJam teardown boards), **Notion**. If Mobbin is missing, say "Missing connector: Mobbin. Teardown uses public sources only and has weaker evidence", and continue with web research.

## Method

1. **Check connectors.**
2. **Set the scope:** the job or flow, 4–8 products (direct competitors, adjacent products, and one best-in-class from outside the category), platforms.
3. **Search Mobbin:**
   - Search **flows** for the end-to-end journey (for example "onboarding", "account recovery").
   - Search **screens** for individual states (empty, error, success, confirmation).
   - Search **sections** for specific UI patterns (filters, pricing tables, steppers).
   Filter by platform; prefer recent captures.
4. **Create a Mobbin collection** named `<initiative> – benchmark – <yyyy-mm>`, **save** every screen and flow you use as evidence, and **add a comment** to each with the teardown note (step, pattern, friction, heuristic and severity).
5. **Tear down each flow** with the teardown framework.
6. **Score** each product against the heuristics checklist.
7. **Build the benchmark matrix.**
8. **Identify patterns:** common (table stakes), differentiating (worth considering), and anti-patterns (avoid). Compare with the industry's common patterns from references.
9. **Build teardown boards** in the chosen format (FigJam: one row per product, screens in order, sticky notes for friction and patterns), using the real Mobbin screens.
10. **"What changed" digest:** if a previous benchmark exists, compare and list changes per product (new steps, removed steps, new patterns).
11. **Return** the collection link, the matrix and the recommendations.

## Knowledge

### Teardown framework

For each product and flow, record:

| Dimension | What to capture |
| --- | --- |
| Entry point | Where the flow starts, how users find it, what promise is made |
| Steps | Ordered list of screens; count of steps, inputs and decisions |
| Friction | Points of effort, confusion, waiting, forced choices, dead ends, dark patterns |
| Patterns | UI and interaction patterns used (progressive disclosure, inline validation, defaults, social proof, undo) |
| States | Empty, loading, error and success handling |
| Content | Tone, clarity, how errors and legal text are worded |
| Trust | How risk, cost and data use are explained |
| Accessibility signals | Contrast, target sizes, labels, visible focus (from screenshots, as a first indication only) |

### Heuristics (NN/g's 10 usability heuristics)

1. Visibility of system status. 2. Match between system and the real world. 3. User control and freedom. 4. Consistency and standards. 5. Error prevention. 6. Recognition rather than recall. 7. Flexibility and efficiency of use. 8. Aesthetic and minimalist design. 9. Help users recognise, diagnose and recover from errors. 10. Help and documentation.

Score each 0–4 for severity of violation (0 = none, 4 = catastrophe).

### Baymard-style checks for forms and transactional flows

- Ask only for necessary fields; mark optional fields, not required ones (or both, consistently).
- Single-column forms; logical field order; labels above fields.
- Inline validation after leaving a field, never while typing the first characters.
- Error messages next to the field, saying what is wrong and how to fix it.
- Correct keyboard types on mobile; autofill and autocomplete enabled.
- Show total cost and all fees before the final step; no surprises.
- Guest or low-commitment paths before forced sign-up.
- Clear progress indicator for multi-step flows.
- Persistent summary of what the user is committing to.
- Easy edit of previous steps without losing data.

### Benchmark matrix

Rows = products. Columns = steps to complete, required inputs, time-to-value, key patterns, friction count by severity, heuristic score, notable strength, notable weakness, evidence link (Mobbin).

### Tracking competitor changes

- Re-run the same searches on a cadence (monthly or quarterly) and compare with the saved collection.
- Record per product: date, what changed, likely intent, relevance to us.
- Flag changes that touch our roadmap.

## Output

1. **Benchmark matrix** (table).
2. **Teardown boards** built from real Mobbin screens (FigJam or HTML, as chosen), with friction and pattern annotations.
3. **Shared Mobbin collection** link, with a comment on every saved item.
4. **Patterns:** table stakes, differentiators, anti-patterns, each with evidence links.
5. **"What changed" digest** (if a previous benchmark exists).
6. **Recommendations** for Define and Design, and insight entries (source type: desk research; confidence medium at most).

## Quality checklist

- [ ] Every claim links to a real screen (Mobbin item or public source).
- [ ] Every saved Mobbin item has a teardown comment.
- [ ] At least one product from outside the direct category.
- [ ] Friction is rated with severity, not just listed.
- [ ] Dark patterns are named as anti-patterns, never recommended.
- [ ] Benchmarks are labelled as desk research, not user evidence.

## References

Read from `references/`:
- `competitors.md`: the direct and adjacent competitors and best-in-class examples to always include.
- `industry-patterns.md`: common patterns and expectations in the product's industry (applied in step 8).
- `regulatory-patterns.md`: disclosures or steps required by regulation, so required friction is not flagged as bad.
- Previous benchmark collections and digests (for step 10).

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
