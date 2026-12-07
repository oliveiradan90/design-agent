#!/usr/bin/env python3
"""Structure checks for the design-agent plugin.

Run from the repo root:  python3 scripts/check_plugin.py
Exits non-zero if any check fails. CI runs it on every pull request,
next to `claude plugin validate ./design-agent --strict`.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PLUGIN = os.path.join(ROOT, "design-agent")

# Skills the Design Lead (the orchestrator skill `design-agent`) runs itself.
LEAD_SKILLS = {"work-intake", "request-routing", "context-handoff", "release-readiness", "design-retro"}
ORCHESTRATOR = "design-agent"

SKILL_SECTIONS = ["## Purpose", "## When to use", "## Inputs", "## Method", "## Knowledge",
                  "## Output", "## Quality checklist", "## References"]
AGENT_SECTIONS = ["## Role", "## When the orchestrator calls me", "## Skills I use and in what order",
                  "## Inputs I expect", "## Output I return", "## Handoff", "## Rules"]
EMPTY_REFS = ("If `references/` is empty, use the general method and tell the designer "
              "which reference would improve the result.")

# Product-, industry- and stack-specific words that belong in references/ only.
# Extend this list if you find other terms that would tie the plugin to one domain.
FORBIDDEN = re.compile(
    r"\b(bank|banking|fintech|insurance|healthcare|hospital|patient|e-?commerce|retail|shopping|"
    r"grocery|telecom|airline|crypto|react|vue|angular|svelte|next\.js|nuxt|tailwind|swiftui|"
    r"jetpack compose|kotlin|flutter|django|rails|laravel|vercel|netlify|stripe|shopify|"
    r"amplitude|mixpanel|zendesk|launchdarkly|optimizely|statsig)\b", re.I)

errors = []


def err(msg):
    errors.append(msg)


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    return text[4:end] if end != -1 else None


# --- skills ---------------------------------------------------------------
skills = sorted(d for d in os.listdir(os.path.join(PLUGIN, "skills"))
                if os.path.isdir(os.path.join(PLUGIN, "skills", d)))
for s in skills:
    path = os.path.join(PLUGIN, "skills", s, "SKILL.md")
    if not os.path.isfile(path):
        err(f"skills/{s}: missing SKILL.md")
        continue
    text = open(path, encoding="utf-8").read()
    fm = frontmatter(text)
    if fm is None:
        err(f"skills/{s}/SKILL.md: frontmatter must start on line 1")
        continue
    if not re.search(rf"^name: {re.escape(s)}$", fm, re.M):
        err(f"skills/{s}/SKILL.md: `name` must equal the folder name")
    if "description:" not in fm:
        err(f"skills/{s}/SKILL.md: missing description")
    if not re.search(r'^metadata:\n\s+version: "\d+\.\d+\.\d+"', fm, re.M):
        err(f"skills/{s}/SKILL.md: missing metadata.version")
    if re.search(r"^version:", fm, re.M):
        err(f"skills/{s}/SKILL.md: `version` is not a SKILL.md field; use metadata.version")
    for h in SKILL_SECTIONS:
        if h not in text:
            err(f"skills/{s}/SKILL.md: missing section '{h}'")
    if EMPTY_REFS not in text:
        err(f"skills/{s}/SKILL.md: missing the empty-references sentence")
    if s != ORCHESTRATOR and "user-invocable: false" not in fm:
        err(f"skills/{s}/SKILL.md: workflow skills must set user-invocable: false (one entry point)")
    if not os.path.isfile(os.path.join(PLUGIN, "skills", s, "references", "README.md")):
        err(f"skills/{s}: missing references/README.md")

orch = os.path.join(PLUGIN, "skills", ORCHESTRATOR, "SKILL.md")
if os.path.isfile(orch):
    fm = frontmatter(open(orch, encoding="utf-8").read()) or ""
    if not re.search(rf"^name: {ORCHESTRATOR}$", fm, re.M):
        err("the orchestrator skill must keep `name: design-agent`, or the bare /design-agent stops working")
else:
    err("missing the orchestrator skill skills/design-agent/SKILL.md")

if os.path.isdir(os.path.join(PLUGIN, "commands")):
    err("design-agent/commands/ exists: the orchestrator must stay a skill (commands are always namespaced)")

# --- agents ---------------------------------------------------------------
owned = {s: ["design-lead"] for s in LEAD_SKILLS}
for a in sorted(glob.glob(os.path.join(PLUGIN, "agents", "*.md"))):
    name = os.path.basename(a)
    text = open(a, encoding="utf-8").read()
    fm = frontmatter(text)
    if fm is None:
        err(f"agents/{name}: frontmatter must start on line 1")
        continue
    for k in ("name:", "description:", "skills:", "disallowedTools:"):
        if k not in fm:
            err(f"agents/{name}: missing `{k}`")
    if not re.search(r"^disallowedTools:.*\bAgent\b", fm, re.M):
        err(f"agents/{name}: must disallow the Agent tool (only the Design Lead routes work)")
    for h in AGENT_SECTIONS:
        if h not in text:
            err(f"agents/{name}: missing section '{h}'")
    listed = re.findall(r"^\s*-\s+(\S+)\s*$", fm.split("skills:", 1)[1].split("\n\S", 1)[0], re.M) if "skills:" in fm else []
    for entry in listed:
        if not entry.startswith("design-agent:"):
            err(f"agents/{name}: skill '{entry}' must be namespaced as design-agent:<skill>")
            continue
        sk = entry.split(":", 1)[1]
        if sk not in skills:
            err(f"agents/{name}: unknown skill '{sk}'")
        owned.setdefault(sk, []).append(name[:-3])

for s in skills:
    if s != ORCHESTRATOR and s not in owned:
        err(f"skills/{s}: no agent (and not the Design Lead) owns this skill")

# --- manifests and connectors -------------------------------------------
for p in (os.path.join(PLUGIN, ".claude-plugin", "plugin.json"),
          os.path.join(ROOT, ".claude-plugin", "marketplace.json"),
          os.path.join(PLUGIN, ".mcp.json")):
    try:
        json.load(open(p, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{os.path.relpath(p, ROOT)}: invalid JSON ({e})")

mcp = open(os.path.join(PLUGIN, ".mcp.json"), encoding="utf-8").read()
for m in re.finditer(r'"(Authorization|api[-_]?key|token)"\s*:\s*"([^"]*)"', mcp, re.I):
    if "${" not in m.group(2):
        err(f".mcp.json: '{m.group(1)}' must come from an environment variable, never a literal value")

# --- industry-agnostic ----------------------------------------------------
for path in glob.glob(os.path.join(PLUGIN, "**", "*"), recursive=True):
    if not path.endswith((".md", ".json")) or f"{os.sep}references{os.sep}" in path:
        continue
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        m = FORBIDDEN.search(line)
        if m:
            err(f"{os.path.relpath(path, ROOT)}:{i}: '{m.group(0)}' is product-, industry- or "
                f"stack-specific; move it to a references/ folder")

# --- report ---------------------------------------------------------------
agents = len(glob.glob(os.path.join(PLUGIN, "agents", "*.md")))
print(f"{agents} agents, {len(skills)} skill folders "
      f"({len(skills) - 1} workflow skills + the orchestrator)")
if errors:
    print(f"\n{len(errors)} problem(s):")
    for e in errors:
        print(f"  ✘ {e}")
    sys.exit(1)
print("✔ All structure checks passed")
