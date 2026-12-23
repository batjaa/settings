# AI Agent Configuration

This directory is the source of truth for reusable AI agent skills and global
agent instructions.

## Layout

| Path | Purpose |
|------|---------|
| `AGENTS.md` | Canonical global instructions, rendered to `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`. Never edit the rendered copies. |
| `rules/<name>.md` | Path-scoped guidance (`paths:` frontmatter globs). Claude gets them as `~/.claude/rules/`, loaded only when matching files are read; Codex has no rules mechanism, so their bodies are appended to its `AGENTS.md`. |
| `skills/<name>/SKILL.md` | Canonical skill instructions. Keep these provider-neutral when practical. |
| `skills/<name>/scripts/` | Optional deterministic scripts bundled with a skill. |
| `skills/<name>/references/` | Optional reference material a skill can load on demand. |
| `skills/<name>/assets/` | Optional templates or assets used by a skill. |
| `providers/<provider>/skills/<name>/` | Optional provider-specific overlay copied after the canonical skill. |

The sync command installs canonical skills and instructions into
provider-specific locations (`--all` also refreshes the repo copies that
`bootstrap.sh` rsyncs):

```bash
bin/ai-sync --home
```

By default this syncs Claude and Codex:

| Provider | Home targets |
|----------|-------------|
| Claude | `${CLAUDE_HOME:-~/.claude}/skills`, `.../CLAUDE.md`, `.../rules/` |
| Codex | `${CODEX_HOME:-~/.codex}/skills`, `.../AGENTS.md` |

Codex receives a normalized `SKILL.md` frontmatter containing only `name` and
`description`. References to managed skills are also rendered using Codex's
`$skill-name` invocation syntax instead of Claude's `/skill-name` syntax.
Claude receives the canonical file as written, so Claude-only keys such as
`allowed-tools` can stay in the source when needed.

The sync replaces only skill directories whose names exist in `ai/skills`.
Marketplace, system, or manually installed provider skills with other names are
left alone.

## Adding A Skill

1. Create `ai/skills/<skill-name>/SKILL.md`.
2. Use lowercase letters, digits, and hyphens for the directory and `name`.
3. Include YAML frontmatter with at least `name` and `description`.
4. Run `bin/ai-sync --check`.
5. Run `bin/ai-sync --home`.

## Adding A Provider

Add a provider target by setting environment variables, or extend `bin/ai-sync`
with a provider case once the target path is stable.

```bash
AI_SYNC_GEMINI_HOME_SKILLS_DIR="$HOME/.gemini/skills" \
AI_SYNC_GEMINI_FRONTMATTER=passthrough \
bin/ai-sync --provider gemini --home
```

Provider overlays live at `ai/providers/<provider>/skills/<skill-name>/`.
Use overlays only for provider-specific files; otherwise edit the canonical
skill in `ai/skills/`.

## Portable Workflows

Canonical skills describe capabilities and decision requirements. They link to
[SKILL-RUNTIME.md](SKILL-RUNTIME.md), which defines when to ask, reuse prior
answers, continue independent work, and fall back when tools are unavailable.
Sync copies that contract into each installed skill's
`references/skill-runtime.md` and rewrites the link, keeping the installed bundle
self-contained. Edit the shared source, never the generated copies.

Keep provider tool names out of workflow bodies. For example, write “ask about
this unresolved choice” instead of requiring a named question tool. The host's
available tools and mode restrictions decide how. Frontmatter may retain
provider metadata already handled by the renderer. Use provider overlays only
for genuinely provider-specific resources, not forked workflow logic.

`bin/ai-sync --check` checks bodies and supporting Markdown for provider tool/path
dependencies and broken local links. This static check does not prove behavior;
[scenario evaluations](tests/skill-runtime-scenarios.md) cover structured questions,
chat fallback, async waiting, prior authorization and missing capabilities.

Validation requires Python 3 in addition to the sync script's Bash, awk and rsync:

```bash
bin/ai-sync --check
python3 -m unittest discover -s ai/tests -v
bin/ai-sync --all
bin/ai-sync version
```

`AI_SYNC_VERSION` supplies the packaged version; local runs report `dev`.

## Third-Party Plugins And Skills

These come from their vendors and are not managed by `ai-sync`. Claude's enabled
plugins and extra marketplaces are recorded in `.claude/settings.json`, which
`bootstrap.sh` copies over `~/.claude/settings.json`; add new ones there too.

| Name | Install | Update |
|------|---------|--------|
| Stripe (Claude) | `claude plugin install stripe@claude-plugins-official` | `claude plugin marketplace update claude-plugins-official`, then `claude plugin update stripe@claude-plugins-official` |
| Cloudflare (Claude) | `claude plugin marketplace add cloudflare/skills`, then `claude plugin install cloudflare@cloudflare` | `claude plugin marketplace update cloudflare`, then `claude plugin update cloudflare@cloudflare` |
| Cloudflare (Codex) | `codex plugin marketplace add cloudflare/skills`, then `codex plugin add cloudflare@cloudflare` | See `codex plugin --help` |
| Impeccable (both) | `npx impeccable install` | `npx impeccable update --global --no-hooks` |

## Refreshing Imported Skills

[upstreams.json](upstreams.json) records the upstream commit, source tree and local
contract for each imported skill. [UPSTREAM-REVIEW.md](UPSTREAM-REVIEW.md) records
what the latest refresh adopted or excluded. License notices live in `licenses/`.
The reviewed commit means “compared and curated,” not “identical to upstream.”

For gstack, use the copy-gstack skill. For Matt Pocock or another recorded source:

1. Read the recorded local contracts and check canonical/generated copies for
   local edits. Fetch upstream into an isolated checkout and pin its commit.
2. Compare the recorded source revision with upstream, then reconcile substantive
   changes into the canonical skill. Resolve moves/renames by its source identity,
   not just directory name. Preserve local workflow choices; don't install new
   skills or resurrect retired skills as a side effect of updating existing ones.
3. Replace runtime assumptions with the shared contract and capability fallbacks.
   Inspect supporting files, skill references, licenses and invocation policy too.
4. Update provenance and the review dispositions. Validate, run relevant tests,
   reconcile divergent installed copies, then sync both providers with `--all`.

A request to refresh authorizes compatible updates and installation. It does not
require another approval for every skill or phase; ask only about a concrete
unresolved conflict that existing local decisions cannot resolve.
