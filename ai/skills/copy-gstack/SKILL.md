---
name: copy-gstack
version: 2.0.0
description: Refresh the existing gstack-derived skills in this settings repository from upstream, preserving local forks and removing provider/runtime dependencies, then validate and sync them to configured agents. Use for update gstack skills, resync gstack, or copy-gstack requests.
---

**Runtime:** Read [the interaction and capability contract](../../SKILL-RUNTIME.md) before following this workflow.

# Refresh gstack skills

The canonical source is `ai/skills/` in the user's settings repository. Locate
that repository from the current workspace or the installed skill's provenance;
if it is unavailable, ask for its location. Never update only a rendered home
copy: the next sync would erase it.

A request to update these skills authorizes inspection, comparison, compatible
edits, validation, and installation. Do not add per-phase or per-skill approval
prompts. Ask only when an upstream change conflicts with an unresolved user
choice. Existing documented customizations win by default.

## Managed set and local contracts

Read `ai/upstreams.json` for repositories, reviewed revisions, source paths and
local decisions. Refresh only skills already listed there; do not install newly
introduced or previously retired skills implicitly.

| Local skill | Upstream source | Preserve |
|---|---|---|
| plan-ceo-review | plan-ceo-review | Four scope modes and explicit scope decisions |
| plan-design-review | plan-design-review | Seven review passes; existing design system |
| plan-devex-review | plan-devex-review | Eight passes and inline Hall of Fame references |
| plan-eng-review | plan-eng-review | Local eleven-section engineering review |
| autoplan | autoplan | CEO → design (if UI) → eng; no DX phase |
| design-review | design-review | Available browser tools; Tailwind when available |
| devex-review | devex-review | Live evidence with tested/inferred distinctions |
| eng-review | review | Local name; inline specialist/checklist content |
| design-consultation | design-consultation | Project-local DESIGN.md and existing instruction file |
| qa | qa | Available browser tools; inline taxonomy/report template |
| office-hours | office-hours | Local fork: port compatible improvements in place |

`design-html` is retired. Do not restore it or its vendor files. Visual exploration
uses the local design-explore skill.

## 1. Obtain and compare sources

1. Inspect canonical and rendered copies for local edits. Preserve differences
   before installation; never overwrite a divergent home copy without reconciling it.
2. Read upstream in an isolated checkout pinned to a commit. Prefer a fresh fetch
   or clone; a stale local VERSION alone cannot establish that nothing changed.
   Leave the user's upstream worktree, branch and uncommitted changes untouched.
3. Compare each source with the last reviewed revision when available. Read source
   templates and referenced sections, specialists, checklists, and assets. Generated
   upstream markdown may duplicate expanded sections; review each source once.
4. Compare with the canonical skill semantically. Classify substantive additions,
   runtime-only changes, and conflicts with local contracts. A matching filename
   or version is not evidence of content parity.

## 2. Port compatible improvements

Edit canonical files in place. Preserve unique methodology, useful rubrics,
examples and outputs. Do not replace a customized skill wholesale. Bump local
versions for substantive content changes, when the skill has a version field.

Strip upstream preambles, template resolvers, telemetry, session persistence,
learning caches, promotional blocks, automatic model dispatch, browser/design
binary dependencies, and plan-mode bypass instructions. Replace runtime behavior
with the shared contract, without importing its upstream implementation.

- Express questions, searches, file edits, browser use and delegation as capabilities.
  Preserve the actual decision or verification requirement and give a fallback.
- Distinguish interactive reviews from delegated auto-decisions; carry prior answers
  across passes. Avoid repeated approval of the same necessary follow-through.
- Resolve other skills through the session catalog. Keep supporting file links
  relative to the skill; use project-local paths for output artifacts.
- Do not require a particular provider instruction filename. Use applicable project
  guidance; preserve the user's diagram and Tailwind conventions.
- Keep eng-review specialists inline, including new relevant specialist criteria;
  exclude external dispatcher and telemetry mechanics.
- For office-hours, preserve its current structure and voice. Port compatible
  questions, evidence checks and pushback patterns; record rejected changes.

## 3. Record, verify and install

Update `ai/upstreams.json` with the exact reviewed commit, source paths and local
exceptions. Record a concise per-skill disposition in `ai/UPSTREAM-REVIEW.md`:
what was ported, already present, or deliberately excluded. Preserve upstream
license notices under `ai/licenses/`.

Run `bin/ai-sync --check` and the sync tests documented in `ai/README.md`. Repair
ordinary validation failures and rerun; do not ask the user to debug imports.
For interaction changes, exercise structured-input, chat-only, asynchronous,
already-authorized and unanswered-decision scenarios using
`ai/tests/skill-runtime-scenarios.md`. Report live tests separately from simulations.

Run `bin/ai-sync --all` after reconciling installed changes. Verify both configured
providers receive the skills, linked runtime contract, and supporting resources.
Summarize changed skills, retained customizations, upstream revisions, and checks.
Do not commit in upstream repositories or push changes unless the user asked.
