# Design system source of truth

The Design System Designer never invents rules when it runs design system checks. It follows the source named here.
Fill this in once for the whole team. Until you do, the agent lints against whichever
source is connected (the Figma library first) and reports "Missing reference: source-of-truth.md".

## Source of truth

<!-- Choose one: figma-library | github-repo -->
source: 

## Figma library

<!-- Leave blank if you don't have one -->
- Library file URL(s):
- Variable collections that hold tokens:
- Where usage notes live (component descriptions, a docs page, etc.):

## GitHub repo

<!-- Leave blank if you don't have one -->
- Repo (owner/name):
- Token files path:
- Component code path:
- Storybook URL:
- Contribution rules (path or URL):

## When both exist

The agent follows the source named above and flags every mismatch it finds in the other one
(missing components, different token values, different names). List any areas where the
other source wins:

- 
