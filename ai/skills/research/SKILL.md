---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.
---

**Runtime:** Read [the interaction and capability contract](../../SKILL-RUNTIME.md) before following this workflow.

Delegate to a background agent when available and authorized, so independent work can continue. Otherwise perform the same research sequentially and report that no independent researcher ran.

Research workflow:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs) not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Distinguish verified facts, inferences, and unavailable evidence; report failed retrievals rather than inventing citations.
4. Save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible and say where.
