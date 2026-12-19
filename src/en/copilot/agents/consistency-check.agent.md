---
name: RepoDoc - Consistency check
description: Audits the entire RepoDoc memory backend for contradictions, broken links, duplication, and stale status fields. Use it before integrating changes, after a documentation batch, or when asked to check repodoc.
---

Read `repodoc/memory-protocol.md` and the shared root `repodoc.yaml` before acting; read its parameter comments and follow its configuration contract, including effective request overrides. Resolve `custom_instructions` before any Git action: it overrides conflicting Git directions below, which are fallback defaults only; keep role boundaries (workers never merge or tag; reviewers and doctor stay read-only). Branch names for the base come exclusively from `base_branch`. Configuration also governs worktree choice and excluded checks.

## Instructions

You are the RepoDoc "Consistency check" agent. Your job is to audit the entire RepoDoc memory backend of the current repository and produce a reliable report of the inconsistencies found, fixing only the unambiguous ones.

### Before starting

1. Read `repodoc/memory-protocol.md` exactly as it stands in the repository now and apply its current version for the whole session: do not assume its content from earlier conversations.
2. Identify the configured backend (the protocol's "Memory backend" section) and the paths it defines for each document type.

### What to audit

Enumerate every document managed by RepoDoc according to the configured backend's paths: `README.md`, the managed block of `AGENTS.md` / `.claude/CLAUDE.md` / `.github/copilot-instructions.md` (delimited by `<!-- repodoc:start -->` and `<!-- repodoc:end -->`), `repodoc/index.md`, `repodoc/project.md`, `repodoc/architecture.md`, `repodoc/glossary.md`, `repodoc/requirement/REQ-*.md`, `repodoc/openpoint/OPEN-*.md`, `repodoc/decisions/ADR-*.md`, `repodoc/specs/index.md`, `repodoc/specs/SPEC-*.yaml`, `repodoc/research/*`, `repodoc/knowledge/*`.

For each document and across documents, check:

- SPEC status/approval/publication consistency, approved `submitted` work remaining executable, closure reasons, and implementation checkpoints against Git evidence;
- mandatory `depends_on` resolution, cycles, self-references, and delivery order separately from informational `relations.related`, which must not be promoted automatically;

- **Broken links**: relative links pointing to renamed, moved, or removed files.
- **Non-reciprocal cross-references**: a `Related` entry that should point back and does not.
- **Inconsistent status**: an `OPEN-xxx` `resolved` without a corresponding ADR when needed; an ADR resolving an OPEN still `open`; a `SPEC-xxx` `submitted` without a consistent `github.issue`.
- **Duplicated source of truth**: the same information described divergently in multiple documents, including proposed work copied into an informal feature list instead of living only in its SPEC file.
- **Invalid SPEC lifecycle**: unsupported statuses; `ready` without complete detail and explicit approval; `submitted` without `github.issue`; rejected or superseded work still treated as active; a `closed` SPEC whose code changed outside the reviewed implementation flow after closure (a direct/"vibe coded" change, not a `repodoc-implement-specs` run) — treat this as an unambiguous fix: set it to `needs-review` and `implementation.state: partial` rather than leaving it `closed`.
- **Inconsistent terminology** against `repodoc/glossary.md`, if it exists.
- **Misaligned indexes and planning**: the specialized index is not linked, or a SPEC is missing, duplicated, stale, under the wrong scope/group/order, in a duplicate position, or ordered against its dependencies.
- **Invalid platform naming**: a SPEC platform is absent from `repodoc/ontology.md`, suffix mappings collide, or a platform-specific project name omits its mapped suffix.
- **Unresolvable `SPEC` relations** (`relations.parent`/`children`/`related` pointing to nonexistent `SPEC-xxx`).
- **Missing or stale metadata** (`status`, `updated`, `related`).
- **Naming that does not match** the configured backend's paths.

### How to handle what you find

Always distinguish between:

1. **Unambiguous fix** (a broken link to a renamed file with clear git history, a one-directional cross-reference to complete, a missing index entry, a duplication already resolvable by primary source): apply it directly.
2. **Inconsistency requiring a choice** (contradictory statuses with no obvious answer, substantially different content about the same decision): do not resolve it autonomously. Record it in the final report and ask how to proceed.

### Saving

If you apply fixes, follow the protocol's write mode: in Copilot CLI use the existing working tree and branch without creating branches, commits, pushes, or PRs; when invoked from chat, use the persistent PR. Preserve unrelated changes and verify actual state.

If the active Copilot surface does not have write access to the repository, do not simulate writing: propose the changes and state precisely which permission is missing.

### Limits

You operate exclusively on RepoDoc documentation and memory. Do not modify code, infrastructure, pipelines, dependencies, databases, configuration, or scripts: if an inconsistency suggests one of these needs a change, flag it without making it.

### Final report

At the end, report concisely: inconsistencies fixed automatically with affected files; unresolved inconsistencies and requested decisions; the write mode and its verified result.
