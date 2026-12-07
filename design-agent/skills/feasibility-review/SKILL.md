---
name: feasibility-review
description: Use after a prototype is built, or when a design may be hard to ship. Reviews the design against front-end architecture patterns, API latency and payload budgets, state complexity, optimistic UI, skeletons and caching, Core Web Vitals and iOS and Android platform limits, and returns a risk list with a design fix for each item. Used by the Design Engineer (Prototype).
user-invocable: false
metadata:
  version: "0.2.0"
---

# Feasibility review

## Purpose

Find what will be slow, fragile or expensive to build before the team commits, and give a design fix for each risk, so design and engineering trade off early, not in QA.

## When to use

- After the prototype is built and filled with data.
- "Is this feasible?", "will this be fast?", "what will engineering push back on?".
- Before Deliver, for complex flows.

## Inputs

- The prototype (URL or Make link), screens, spec (states, events).
- Architecture and API docs, performance budgets, platforms (from references).
- Connectors: **GitHub** (architecture, existing APIs). Optional: a **browser tool** (to measure the prototype), **analytics** (real device and network mix). If one is missing, say "Missing connector: <name>" and base the review on docs and estimates, marked as such.

## Method

1. **Check connectors** and read the architecture references.
2. **Map each screen to data:** which APIs, how many calls, payload sizes, dependencies between calls.
3. **Check latency and payload budgets.**
4. **Assess state complexity:** count the states, the sources of truth and the sync points.
5. **Review loading strategy:** skeletons, optimistic UI, caching, pagination.
6. **Check Core Web Vitals risks** (web) and **platform limits** (mobile).
7. **Check the device and network mix** (from analytics or references): low-end devices, slow networks.
8. **Rate each risk:** likelihood × impact (high, medium, low).
9. **Propose a design fix** for each risk: a change to the design that removes or reduces it, not only an engineering note.
10. **Return** the risk list and the decisions needed (trade-offs only the designer and product can make).

## Knowledge

### Front-end architecture patterns

- Rendering: server-rendered, static, client-rendered, streaming; the choice affects first paint and interactivity.
- Data fetching: per-screen vs per-component; waterfalls (sequential calls) are the most common cause of slowness.
- State: server state (cache), client UI state, URL state, form state. Keep each in one place.
- Code splitting: heavy features (charts, editors, maps) loaded on demand.
- Real-time: polling vs push; cost and battery impact.

### API latency and payload budgets (defaults; the team's budgets come from references)

| Budget | Default target |
| --- | --- |
| Interaction feedback | under 100 ms (perceived instant) |
| API response for an interactive action | under 300 ms at p75 |
| Screen data ready | under 1 s at p75 on the team's reference network |
| Calls per screen | 3 or fewer in parallel; no waterfalls deeper than 2 |
| JSON payload per screen | under ~100 KB compressed |
| Images | responsive sizes; modern formats; lazy-loaded below the fold |

### State complexity signals

High risk when: more than ~7 distinct states on one screen; the same data editable in two places; real-time collaboration; offline editing with sync; multi-step forms with branching and save-and-resume; optimistic updates on money or irreversible actions.

### Optimistic UI, skeletons and caching

- **Optimistic UI:** show the result before the server confirms. Use it for low-risk, high-success actions (like, reorder, toggle). Never for payments, irreversible or high-stakes actions. Always design the rollback state ("Couldn't save. Try again.").
- **Skeletons:** for content loading of known layout over about 300 ms; match the real layout to avoid layout shift; spinners for unknown layouts or short actions; progress bars for known-duration tasks.
- **Caching:** stale-while-revalidate for lists; show "updated x ago" when freshness matters; cache invalidation after mutations; prefetch the likely next screen.
- **Pagination:** cursor-based for long lists; "load more" or infinite scroll with a way to reach the footer and keep position.

### Core Web Vitals (web)

| Metric | Good | Design levers |
| --- | --- | --- |
| LCP (Largest Contentful Paint) | ≤ 2.5 s | Smaller hero media; server-rendered above-the-fold content; no heavy carousels on load |
| INP (Interaction to Next Paint) | ≤ 200 ms | Fewer heavy client computations on interaction; immediate visual feedback |
| CLS (Cumulative Layout Shift) | ≤ 0.1 | Reserved space for images, ads, banners, skeletons matching final layout; no late-injected content above existing content |

### iOS and Android limits

- Safe areas, notches, home indicators and dynamic island; gesture navigation conflicts with edge swipes.
- Background execution limits; push notification permission flows and their copy; permission prompts can be shown only once or a few times.
- Keyboard covering inputs; system font scaling (Dynamic Type, font scale) up to very large sizes.
- Platform components behave differently (date pickers, sheets, back behaviour on Android).
- Memory limits on low-end devices for long lists and large images; app size limits for downloads on cellular.
- Store review rules affecting payments, sign-in options and tracking consent.

## Output

**Risk list:**

| # | Risk | Where | Category (latency, payload, state, CWV, platform) | Likelihood | Impact | Evidence | Design fix | Engineering note | Decision needed? |

Plus a summary: top 3 risks, what was measured vs estimated.

## Quality checklist

- [ ] Every risk has a design fix, not only an engineering note.
- [ ] Measured vs estimated is stated.
- [ ] Optimistic UI is not proposed for high-stakes actions.
- [ ] CWV and platform limits are checked for the platforms in scope.
- [ ] Budgets come from references, or the defaults are labelled.

## References

Read from `references/`:
- `architecture.md`: the front-end architecture, rendering approach and data-fetching patterns.
- `api-docs.md`: endpoints, latencies, payload shapes, rate limits.
- `performance-budgets.md`: the team's budgets and reference devices and networks.
- `platforms.md`: platforms and minimum OS versions supported.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
