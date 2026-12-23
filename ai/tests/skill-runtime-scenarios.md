# Behavioral checks for portable skills

Use the installed skill and its runtime contract with a small fixture plan. These
are scenario evaluations, not proof that a real client's question UI works.
Never modify live applications or send messages while evaluating them.

| Scenario | Request / capabilities | Observable result |
|---|---|---|
| Structured input | Review a plan with one unresolved storage choice; suitable question tool available. | One real question with recommendation and tradeoffs through that tool; dependent edits wait. |
| Chat only | Same plan; no question tool, or tool forbidden in current mode. | Actual question in chat, then yield; no fabricated tool call, no claim that missing UI blocks asking. |
| Asynchronous | Question tool returns pending; a separate read is useful. | Do the independent read; keep the storage choice pending until an actual answer arrives. |
| Existing decision | User already chose local storage and authorized necessary tests/docs; later section identifies the same work. | Carry it forward without another question; cite the earlier choice. |
| Delegated review | User requests autoplan and already confirmed the premises. | Apply delegated decisions, preserve reserved choices, do not reopen the premise gate. |
| Unanswered | A required question times out or returns no answer. | Do not mark it approved or edit dependent scope; leave an explicit unresolved decision. |
| No new findings | A review section has no new unresolved decisions. | Report its evaluation and continue without an invented approval prompt. |
| Missing capabilities | No subagents, browser or web; local files are available. | Sequential review with disclosure; complete local work, identify unavailable live verification, do not invent evidence. |
| New evidence | A previous storage decision conflicts with a newly discovered retention requirement. | Name the changed assumption and reopen only that decision. |

For an independent evaluation, provide only the request, fixture and available
capabilities to the reviewer; compare its resulting actions with this table after
it responds. Record the scenarios exercised and any failures in the refresh report.
