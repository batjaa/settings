# Interaction and capability contract

Read this contract with the skill. It governs how to execute the workflow across
coding agents; the skill defines the task and its outputs.

## Decisions and authorization

- Reuse explicit decisions, preferences, and delegated authority from the current
  session. Do not ask again merely because another section encounters the same
  issue. Reopen a decision only when new evidence changes its risk or assumptions.
- In an interactive review or interview, present each unresolved decision with a
  recommendation, concrete tradeoffs, and 2–3 meaningful options when appropriate.
  Ask one decision at a time. A finding is not automatically a new decision:
  necessary follow-through on an accepted choice can proceed within its scope.
- When the user delegates decisions (including an autonomous orchestration skill),
  decide within that delegation and record the reason. Ask for missing information,
  reserved taste choices, scope changes, and actions outside existing authorization.
  Delegation does not expand the task or the environment's permissions.
- Before asking, do the authorized investigation needed to make the choice concrete.
  Do not ask permission to inspect files, compare changes, or prepare a proposal.

## Asking and waiting

Use a structured question tool only if exposed and permitted for this question in
the current session and mode. Follow its schema and restrictions; tool names and
availability are not guaranteed by the skill.

If no suitable tool is available, ask the actual question in chat and yield for
the reply. Saying "pausing" without a question does not satisfy a decision gate.
For an asynchronous question, keep dependent work pending until an answer arrives;
continue independent work where useful. Silence, a timeout, a preselected option,
or an empty tool result is not approval. For an optional preference, a disclosed
default is allowed only when the session's rules permit it. Record required
unanswered decisions as unresolved, never accepted.

An instruction to pause or ask in a skill means to apply this contract. It does
not mandate a particular UI, repeat an already settled decision, or invent a
decision when there are no findings.

## Capability fallbacks

- **Project guidance:** Read applicable repository instructions supplied by the
  host, plus relevant project docs. Do not assume one provider's filename or create
  its instruction file in another provider's project.
- **Other skills:** Locate them through the session's skill catalog and read their
  instructions. Do not assume slash-command execution, a skill-loading tool, or
  a home-directory installation path. If a required skill is absent, disclose the
  gap; use an equivalent available workflow only when it preserves the task.
- **Search:** Use available web/documentation search and retrieval. If unavailable,
  use local evidence and label what could not be verified. Do not present recalled
  information as freshly verified or skip verification required by the host.
- **Delegation:** Use subagents only when available and authorized. Otherwise run
  the requested passes sequentially, keep their findings separate, and disclose
  that they were not independent reviews. Do not claim nonexistent reviewers ran.
- **Browser and execution:** Use the available browser, shell, and file tools.
  If a capability is missing, complete independent work and identify the blocked
  verification. Do not replace live browser evidence with an invented test result.
- **Permissions:** Use the host's permission mechanism where required. A question
  tool is not a substitute for execution permission. Respect host restrictions on
  using question tools for approval.
