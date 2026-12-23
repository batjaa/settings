# Curated skill refresh — 2026-09-27

Reviewed gstack [1.91.2.0](https://github.com/garrytan/gstack/commit/01593aa67c94780528e8f5121e47362502410ced)
and Matt Pocock's skills at [c55ee460](https://github.com/mattpocock/skills/commit/c55ee46073ed923f86ce59a5eb3b6d895095d1b7).
Exact source directories and tree hashes are in [upstreams.json](upstreams.json).
These are curated forks, not wholesale mirrors. Local workflow choices take
precedence over incompatible upstream changes.

## Update — 2026-12-23

The sections after this one describe the 2026-09-27 refresh.

**Matt Pocock:** reviewed in full through
[9ea1c1c1](https://github.com/mattpocock/skills/commit/9ea1c1c10c8cb59cb34d2f9f3c9f20199c144280).
Eight of the nine imported skills changed; to-spec did not.

| Skill | Adopted | Not adopted |
|---|---|---|
| grilling | Word each question so "yes" accepts the recommendation | Batch-round and subagent wording |
| tdd | Mock drift anti-pattern | Per-seam catches/misses notes |
| domain-modeling | Qualify generic nouns | Rename of CONTEXT.md to GLOSSARY.md, which would strand existing repositories; bolding terms inside definitions; deleting superseded ADRs instead of marking their status |
| implement | None | Commit before review; the local gate reviews first |
| to-tickets | None | Omitting Blocked by lines when native edges exist; local tickets always carry them |
| wayfinder | None | Tracker-hosted map changes; the local roadmap is Markdown |
| prototype, research | None | Shortened pointers and fresh-context subagent wording |

**gstack:** one rule cherry-picked from
[1.113.3.0](https://github.com/garrytan/gstack/commit/f84c8497940788c4547f0ace8a435bc12e838aa7):
the data-model preference in plan-eng-review. This was not a full review. All 11
imported skills changed upstream, and the reviewed revision stays at 1.91.2.0, so
the next refresh must still compare from there.

## gstack: 11 existing skills reviewed and refreshed

| Skill | Ported or reconciled | Preserved / excluded |
|---|---|---|
| plan-ceo-review | Review depth, neutral selective expansions, decision continuity, concrete repository patterns | Four scope modes and local structure; no runtime handoff machinery |
| plan-eng-review | Fixed target, proposed vs observed evidence, approved baseline, independent choices, save/readback verification, shared-code criteria | Eleven sections; no upstream four-section rewrite, native payload ledger or mandatory helper logs |
| plan-design-review | Cross-pass decision reuse, six scored passes plus decision register, weakest-pass overall score, surface classification, structured token references | Seven passes; no mandatory design binary or format migration |
| plan-devex-review | Timing boundaries, observed/documented/predicted evidence, comparable benchmarks, DX POLISH scope discipline | Eight passes and inline Hall of Fame; illustrative times are not live benchmarks |
| autoplan | Phase readback and semantic reconciliation, visible phase reports, accurate reviewer status | CEO → design → eng; no DX phase, snapshot helper or external model dispatch. Fixed stale engineering section numbers and ambiguous final approval |
| design-review | Reload/reproduction, baseline console checks, distinct evidence runs, detector status and existing DESIGN.md format | Existing browser tools and local report paths; no Aside dependency |
| devex-review | Real session evidence, human vs automated timing, links-present vs destinations-tested | Browser and CLI coverage remain separate; no Aside or origin-specific browser policy |
| eng-review | Shared-code and simplification advice, advisory/defect separation, concrete deliverable checks, decision continuity, testing diagram evidence, revised duplicate-behavior criteria | Local name and inline specialists; other six existing specialist checklists unchanged upstream. No generated helper fingerprints/telemetry |
| design-consultation | Update/fresh/cancel routing, PRODUCT.md reuse, brief continuity, font verification and fallback, competitor research limitations | Local DESIGN.md template and existing file format; no forced open-format conversion, taste history or external reviewers |
| qa | Before/after reproduction and console/state evidence | Most upstream changes replace browser runtime; retain local tooling, taxonomy and report |
| office-hours | Concise decision records, rejected-alternative summaries, smart skipping, explicit project-local handoff | Patch local fork in place; no promotional closing, builder profiles or global dual-write storage |

All imports exclude upstream preambles, telemetry, resolver placeholders, browser
binaries, model dispatch, global storage hooks and permission/mode bypass rules.
Retired design-html remains retired; no new upstream skills were installed.

## Matt Pocock: 9 existing skills reviewed and refreshed

Repository history identifies these nine as the imports in commit `30b88af`.

| Skill | Ported or reconciled | Preserved / excluded |
|---|---|---|
| grilling | Design tree, prerequisite frontier, recomputation after answers, explicit finish condition | One question at a time; no upstream batch rounds or mandatory subagent |
| domain-modeling | Updated trigger description and current glossary/ADR references | Existing domain vocabulary, lazy file creation and docs/adr conventions |
| prototype | Shareable HTML logic demo, domain-language state, free play and guided scenarios, preserve decision evidence | Tailwind, design-explore routing, safe optional archival; no automatic publishing |
| tdd | Interface/seam vocabulary and current support references (tests.md/mocking.md unchanged) | Spec-agreed seams, no reconfirmation, review-owned refactoring; no mandatory codebase-design dependency |
| research | Primary-source workflow retained; missing evidence and sequential fallback explicit | No mandatory background agent; one findings artifact |
| wayfinder | Human decision ownership, dependency frontier, explicit out-of-scope handling | Markdown module roadmap and one decision per session; no tracker-hosted map replacement |
| to-spec | Existing seams preferred, reused decisions, prototype-source evidence | Markdown specs and review handoff; no issue publication or fixed triage labels |
| to-tickets | Full source context and expand–contract integration-branch exception | Tracker abstraction, module parent/children and local file conventions |
| implement | Focused checks during implementation, completion suite and explicit blockers | One ticket, implementation-review, commit-and-push and tracker close-out; upstream's shorter workflow does not replace these |

No new upstream discovery/invocation policy was imported. Existing local policies
remain intact. Provider-specific metadata is still handled by ai-sync.

## Verification

- Canonical portability and local-reference checks, including supporting Markdown.
- Isolated sync tests: both providers and repo/home targets, standalone runtime
  bundle, invocation/frontmatter rendering, idempotence, unmanaged skill preservation,
  failed validation, dry run and injected version.
- Independent nine-scenario simulation against engineering review/autoplan and the
  runtime contract. This caught repeated-gate wording, ambiguous challenge approval,
  outdated section numbers, threshold and confidence inconsistencies; corrected.
- Actual question widgets and unavailable browser clients were not live-tested;
  scenario simulations test instruction behavior, not client UI integration.
