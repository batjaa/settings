---
name: drive-feature
description: Drive an agreed feature through implementation using Symphony workers while the main session owns planning, dispatch, blockers and integrated acceptance. Use when the user wants to deliver a feature with Symphony, continue a coordinated feature, or supervise its worker tickets.
---

**Runtime:** Read [the interaction and capability contract](references/skill-runtime.md) before following this workflow.

# Drive Feature

The main session owns the feature outcome. Symphony workers own bounded coding
tickets. Publishing tickets is an intermediate step: keep coordinating until the
agreed completion gate passes, the user pauses, or progress needs a concrete
user decision or external prerequisite. This skill does not install a background
supervisor; workers can continue independently while this session is inactive.

## Establish the delivery contract

Read the approved spec/review, repository instructions and Symphony runbook.
Inspect existing parent/child issues, PRs and live worker state before dispatching
or creating duplicates. Use the available tracker skill for tracker operations.
Identify the active feature, accepted scope, completion gate, budget and environment
access from the conversation and repository. Reuse approvals already given.

Keep unresolved product/design choices in the main session. Default delivery is
reviewed code merged to the default branch plus integrated behavioral evidence;
deployment, activation, customer contact and paid tests need their agreed scope.
Account for existing automatic deployment on merge rather than claiming merging
cannot deploy. Do not reopen unrelated paused work or increase attempt budgets.

Maintain a compact record at `docs/delivery/<feature>.md`, or the repository's
existing equivalent. Record:

- Spec/review, parent/tickets, accepted decisions and scope boundaries.
- Current phase and timestamp; distinguish proposed, published, dispatched,
  implemented, merged, verified and released.
- Dependency frontier, worker ownership, shared-file scheduling and next action.
- Relevant revisions, verification receipts, blockers and decisions still needed.
- The module acceptance checklist and remaining evidence, including exclusions.

This record is a resumable summary, not a second scheduler. Read live GitHub and
Symphony state on resume; stale prose cannot authorize redispatch or reset a hold.
Keep secrets, raw customer data and noisy polling history out of it. Commit coherent
checkpoints with only task-owned files; publish required specs before workers fetch.

## Prepare and dispatch

Use the available to-tickets skill to draft demoable vertical slices and verify
their genuine dependencies. Reuse an approved breakdown; otherwise perform its
granularity check unless the user has delegated that decision. When used within
this workflow, its final handoff returns here instead of ending feature ownership.
The implement skill's one-ticket context remains appropriate for an individual
worker; it is not the lifetime of the coordinator session.

Create the organizing parent and children using the repository tracker contract.
When actionable issues are auto-admitted, create each child with the draft hold
in the initial request. Verify bodies, native parent/dependency links and the
published spec revision before releasing any child. Leave organizing parents out
of the implementation queue. If publication stops halfway, preserve the draft
holds and resume idempotently from the recorded issue IDs.

Release only the authorized frontier. Observe the current available slots and
host resource locks. Parallelize independent slices; serialize shared contracts,
migrations, overlapping modules and integration work. Keep scheduling holds
distinct from semantic dependencies. Do not fill slots with artificial work.
Release newly eligible held children as preceding contracts land and verify.

## Coordinate the feature

Follow worker phase, PR head, review, CI and delivery receipts. While awaiting
workers, inspect integration seams, prepare acceptance fixtures or resolve
independent prerequisites. Use bounded waits and meaningful progress updates.
Do not end solely because tickets have been created or the first PR has merged.

This workflow authorizes scoped issue/PR coordination: publish agreed requirements,
concrete repair feedback, evidence and progress on this feature's tracker items.
It does not authorize unrelated messages or notifications. Keep one current
summary, and avoid repetitive comments that invalidate workers' cached plans.

- Routine implementation/review failures: let the existing repair loop work;
  supply actionable reproduction or missing context within the agreed scope.
- Access, environment or CI failures: diagnose first; perform authorized reversible
  repairs or host-only verification. Resume only through documented eligibility
  and recovery controls. An exhausted budget requires an explicit extension.
- Stalled/repeated partial work: compare the actual acceptance gap to the latest
  instructions and evidence. Correct obsolete feedback; never demand unchanged
  expensive checks or invent extra milestones to keep a worker busy.
- Main-session code repair: avoid simultaneous writes to a worker's checkout.
  Use an isolated checkout and coordinate ownership; retain independent review and
  exact-revision verification/merge gates. Do not silently become a second builder
  on the same branch.
- Human decision: ask only for the unresolved product, budget, access or delivery
  choice. Continue independent approved work where possible; report a precise
  blocker if nothing can advance. Silence is not approval.

Fresh independent review, required local/browser checks and exact-head CI remain
the delivery authority. Do not bypass them, close incomplete issues, reset budgets,
or satisfy dependencies through an intermediate merge. Recover stale leases only
under the host runbook, preserving work and inspecting surviving processes.

## Accept the complete feature

Verify the assembled user journeys against the approved feature criteria on the
integrated revision. Include the relevant cross-ticket negative paths and actual
runtime/UI evidence. Reuse valid receipts for unchanged code and environment;
do not equate green component tests with an integrated demonstration.

Keep synthetic, real-process, configured-provider and production evidence distinct.
Map every required criterion to evidence or a named unmet gate. A feature is not
complete merely because all children are closed. Roll up the parent and roadmap
only after the agreed feature completion gate passes; otherwise distinguish coding
completion from release or other outstanding acceptance. Use the existing release
worker and actual named human checks when release is within scope.

Report what shipped, the tested revision, what the user can try, and material
limitations. On interruption or pause, persist the next action and actual worker
state. Do not imply continuous supervision after the session stops. A request to
pause this coordination does not silently stop workers; if the user pauses the
feature itself, apply the documented worker pause and verify its effect.
