---
name: grilling
description: Grill the user about a plan, decision, or idea. Use when the user wants to stress-test their thinking or uses a grill trigger phrase.
---


**Runtime:** Read [the interaction and capability contract](../../SKILL-RUNTIME.md) before following this workflow.

Map the discussion as a **design tree**: each decision branches into decisions
that depend on it. The **frontier** contains only decisions whose prerequisites
are settled. Choose the question that unblocks the most useful next discussion,
give your recommended answer, and wait for the user's reply.

**Ask one question at a time.** Word it so that "yes" accepts your recommended
answer. After each answer, recompute the frontier. Do not ask downstream questions
while their prerequisites are unknown. Keep settled choices and unresolved branches
visible so nothing silently disappears.

Finding facts is your job: inspect the codebase, available tools, or primary
sources instead of asking the user for facts you can look up. Delegate independent
research only when available and authorized; otherwise investigate directly.
A pending investigation blocks only its dependent questions.

The decisions belong to the user unless explicitly delegated. The session is
done when every relevant branch has been resolved or explicitly deferred and the
frontier is empty. Do not enact the plan until the user confirms shared understanding.
