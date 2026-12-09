---
name: ux-copy
description: Use when screens need copy or existing copy needs review. Writes interface text in the team's voice and tone using content patterns for errors, empty states, confirmations and CTAs, plain language, inclusive language and the industry and legal phrasing from references, with reasoning for each choice. Used by the UX Writer (Design).
user-invocable: false
metadata:
  version: "1.0.0"
---

# UX copy

## Purpose

Write interface text that helps people act: clear, short, consistent with the brand voice, inclusive, and legally correct. Every string is explained, so reviewers know why it says what it says.

## When to use

- New screens need copy, or a copy review is requested.
- Errors, empty states, confirmations, onboarding, notifications, legal disclosures and consent.
- After localization reports text that doesn't fit.

## Inputs

- Screens and states (Figma links) and the spec.
- Brief slice: users, tone context (for example a high-stakes or a casual moment).
- Glossary of product terms.
- Connectors: **Figma** (read screens and update text layers). Optional: **Notion**. If Figma is missing, say "Missing connector: Figma" and return a copy deck keyed by screen and element.

## Method

1. **Check connectors** and read the voice and tone guide, glossary and legal phrasing from references.
2. **Inventory strings** per screen and state: headings, body, labels, placeholders, helper text, buttons, links, errors, empty states, toasts, dialogs, notifications, alt text, accessible names.
3. **Set the tone** for each moment with the tone map (voice stays constant; tone adapts).
4. **Write with the content patterns** below.
5. **Apply plain language** and the inclusive language checks.
6. **Apply required legal and industry phrasing** from references exactly as given. Never paraphrase legal text.
7. **Check length** against the component limits and localization expansion (leave room for about 30–40% growth).
8. **Write the reasoning** for each non-trivial string (pattern used, tone, constraint).
9. **Update Figma text layers** if requested and connected, keeping text styles; never detach components to change text.
10. **Return** the copy deck, the terminology choices you made (with reasoning, for the decision log) and open items (for example legal review needed). Don't wait for answers: choose and log, and put a marked placeholder where legal wording is missing.

## Knowledge

### Voice and tone

- **Voice** = the brand's personality, constant (from references).
- **Tone** = adjusted to the user's situation:

| Moment | Tone |
| --- | --- |
| Success, routine | Light, brief |
| Error, blocked | Calm, direct, helpful; no humour; no blame |
| High stakes (money, personal data, irreversible actions) | Precise, serious, reassuring, explicit about consequences |
| Onboarding, empty states | Encouraging, action-oriented |
| Legal, consent | Clear and complete; plain-language summary plus the required text |

### Content patterns

- **Error messages:** say **what happened**, **why** (if known and useful), and **what to do next**. Put it next to the problem. No codes without explanation, no blame ("You entered…" → "This date is in the past. Choose a date from today onward."). Never only "Something went wrong": add the next step.
- **Empty states:** what this area is for + why it's empty + the primary action. Different copy for first use vs no results ("No results for 'x'. Check the spelling or try fewer filters.").
- **Buttons and CTAs:** verb + object ("Save changes", "Send invoice"); the label predicts the result; avoid "OK", "Submit", "Click here"; destructive actions are named exactly ("Delete project").
- **Confirmation dialogs:** title as a question naming the action ("Delete 3 files?"); body states the consequence and whether it can be undone; buttons repeat the verb ("Delete" / "Cancel").
- **Success messages:** confirm what happened and what's next ("Payment sent. It usually arrives within 1 working day.").
- **Labels and helper text:** labels are nouns, short, always visible (never placeholder-only); helper text explains format or why we ask.
- **Notifications:** lead with the most important information; one action per notification.
- **Alt text and accessible names:** describe purpose, not appearance; decorative images get empty alt text.

### Plain language

- Front-load the important words; one idea per sentence; sentences under about 20 words.
- Common words over jargon; explain unavoidable terms once.
- Active voice; address the user as "you".
- Numerals for numbers; specific over vague ("in 2 minutes" over "shortly").
- Sentence case for headings and buttons (unless the voice guide says otherwise).
- Aim for a reading age of about 9–11 years for general audiences.

### Industry and legal phrasing

- Disclosures, consent text, terms, risk warnings and regulated wording come **only** from references, copied exactly, with the source cited.
- Pair required legal text with a plain-language summary when allowed.
- Consent must be specific, informed, unambiguous and as easy to withdraw as to give; never pre-ticked; never bundled with unrelated terms.
- If required wording is missing from references, put a marked placeholder ("[Legal review needed: <what>]"), list it as an open item, and do not invent it.

### Inclusive language

- Gender-neutral terms ("they", "everyone", "people"); don't assume family structure or names.
- No ableist metaphors ("crazy", "blind spot", "lame"); person-first or identity-first language as the community prefers.
- Don't rely on idioms, cultural references or humour that don't translate.
- Don't use sensory-only instructions ("click the green button"; use the label instead).
- Neutral, respectful examples and names; diverse but not tokenistic.

## Output

A copy deck per screen:

| Screen / state | Element | Copy | Pattern / tone | Reasoning | Char count / limit | Notes (legal, localization) |

Plus: updated Figma text layers (links) if requested; a list of strings needing legal review; glossary additions.

## Quality checklist

- [ ] Every error says what happened and what to do next.
- [ ] Every empty state has a next action.
- [ ] Every button is verb + object and predicts the result.
- [ ] Legal text is copied exactly from references, or flagged for review.
- [ ] Inclusive and plain language checks pass.
- [ ] Length leaves room for expansion.
- [ ] Terms match the glossary.

## References

Read from `references/`:
- `voice-and-tone.md`: the brand voice, tone map, word list (use / avoid), capitalisation rules.
- `glossary.md`: product terms and their approved translations.
- `legal-phrasing.md`: disclosures, consent text, terms and required wording per market (used in step 6).
- `content-patterns.md`: the team's own patterns, which override the defaults.

If `references/` is empty, use the general method and tell the designer which reference would improve the result.
