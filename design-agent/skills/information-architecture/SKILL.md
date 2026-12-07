---
name: information-architecture
description: Use when content or features need structure, navigation or labels, or when people can't find things. Runs content inventories and audits, builds sitemaps, chooses navigation models, defines taxonomy and labels, maps objects (OOUX), and plans or analyses card sorts and tree tests. Used by the UX Designer (Define).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Information architecture

## Purpose

Give the product a structure people understand: things are where users expect them, named the way users name them, and reachable by a path they can follow.

## When to use

- New product areas or many new features.
- "Users can't find…", "the navigation is confusing", "where should this live?".
- Before designing navigation, settings or content-heavy screens.

## Inputs

- The current structure (live product, sitemap, Figma), the content and feature list.
- Brief slice: users, JTBD, scope.
- Research on mental models; search logs and analytics on navigation paths.
- Connectors: **Figma** (FigJam for sitemaps). Optional: **analytics** (paths, search terms), a **browser tool** (to crawl the live product), **Notion**. If one is missing, say "Missing connector: <name>" and work from what was provided.

## Method

1. **Check connectors.**
2. **Content inventory:** list every page, screen, section and object: ID, title, URL or location, type, owner, last updated, traffic.
3. **Content audit:** rate each item: keep, update, merge, remove (ROT: redundant, outdated, trivial).
4. **Object mapping (OOUX):** identify the core objects users think in, and their attributes, relationships, actions (CTAs) and states.
5. **Taxonomy and labels:** group objects and content; draft labels in the users' vocabulary (from research and search logs).
6. **Choose the navigation model** with the table below.
7. **Draft the sitemap** (FigJam), showing levels, global and local navigation, and cross-links.
8. **Plan validation:** an open or closed card sort to learn grouping; a tree test to check findability of the draft. Write tasks and success criteria.
9. **Analyse results** if provided: card sort similarity matrix and dendrogram; tree test success, directness, time and first click per task.
10. **Wayfinding:** define how users know where they are, where they can go and how to get back.
11. **Return** the sitemap, the navigation model, the taxonomy and the test plan or results, plus decisions needed (label choices, model choice).

## Knowledge

### Navigation models

| Model | Structure | Use when | Watch out |
| --- | --- | --- | --- |
| Hierarchical (tree) | Parent → children, several levels | Large content sets with clear categories | Deep trees hide content; keep 3 levels or fewer where possible |
| Hub-and-spoke | Central hub; each task is a spoke that returns to the hub | Focused tasks done one at a time (mobile, setup) | Hard to switch tasks without returning |
| Tabbed (flat) | 3–5 peer sections always visible | Few top-level areas used frequently | Doesn't scale beyond about 5 |
| Nested (doll) | Linear drill-down into more detail | Sequential content, detail views | Users get lost without breadcrumbs or back |
| Faceted (filters) | Many attributes combine | Large catalogues of similar objects | Needs a clean taxonomy |
| Sequential (wizard) | Fixed order of steps | Complex one-time tasks | No overview; show progress |

Combinations are common (tabs at the top, hierarchy inside).

### Taxonomy and labelling

- Labels use users' words (research, search logs, support tickets), not internal or org-chart names.
- Mutually exclusive, collectively exhaustive categories where possible.
- Consistent grammar (all nouns, or all verbs), specific over vague ("Billing" over "Account stuff"), short (1–2 words for navigation).
- Avoid "Misc", "Other", "More" as primary categories.
- Use a controlled vocabulary for tags; synonyms map to one preferred term.

### OOUX (object mapping)

1. **Objects:** nouns users care about.
2. **Relationships:** how objects nest or connect.
3. **Calls to action:** what users can do with each object.
4. **Attributes:** core content and metadata, and which are filterable and sortable.
Objects with their own identity usually deserve their own screen (list + detail).

### Card sorts and tree tests

| | Card sort | Tree test |
| --- | --- | --- |
| Question | How do users group and name things? | Can users find things in this structure? |
| Types | Open (users name groups), closed (fixed groups), hybrid | Text-only tree, task-based |
| Sample | 15–20 open; 30+ closed | 30–50 per tree variant |
| Cards / tasks | 30–60 cards | 8–10 tasks, randomised |
| Analyse | Similarity matrix, dendrogram, label frequency | Success rate, directness (no backtracking), time, first-click correctness, where people went wrong |
| Good result | Clear clusters with above 60% agreement | Above 70% success per task; low backtracking |

### Findability and wayfinding

- Users must always be able to answer: Where am I? Where can I go? How do I get back? What is here?
- Tools: clear page titles matching the link clicked, selected state in navigation, breadcrumbs for depth, consistent placement of global navigation, search with a clear scope, signposting of related content.
- Information scent: link labels predict what is behind them.

## Output

1. **Content inventory and audit** (table).
2. **Object map** (objects, attributes, relationships, CTAs).
3. **Taxonomy** (categories, preferred labels, synonyms).
4. **Navigation model** with rationale.
5. **Sitemap** in FigJam, linked.
6. **Card sort and tree test** plan (tasks, sample, success criteria) or results with analysis.
7. **Wayfinding rules.**
8. **Decisions needed.**

## Quality checklist

- [ ] Labels come from user vocabulary, with sources.
- [ ] Every item from the inventory has a place or a removal reason.
- [ ] The navigation model choice is justified against the table.
- [ ] Depth is 3 levels or fewer for primary tasks, or the reason is stated.
- [ ] A tree test is planned before the structure is called final.
- [ ] Navigation patterns map to existing design system components.

## References

Read from `references/`:
- `current-sitemap.md` or a link to the live structure.
- `glossary.md`: domain terms and the team's preferred labels.
- `search-logs` exports and top search terms.
- `navigation-components.md`: the navigation components the design system provides.
- Regulatory rules on where certain content must appear (from references only).

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
