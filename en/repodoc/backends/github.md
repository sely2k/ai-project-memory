## Backend: GitHub

```text
GITHUB_REPOSITORY: <owner>/<repo>
```

> Replace the placeholder with the target project repository before use.

### Paths

| Type | Path |
|---|---|
| `README` | `README.md` |
| `AGENTS` | `AGENTS.md` |
| `index` | `repodoc/index.md` |
| `project` | `repodoc/project.md` |
| `architecture` | `repodoc/architecture.md` |
| `glossary` | `repodoc/glossary.md` |
| `ontology` | `repodoc/ontology.md` |
| `REQ-xxx-<title>` | `repodoc/requirement/REQ-xxx-<title>.md` |
| `OPEN-xxx-<title>` | `repodoc/openpoint/OPEN-xxx-<title>.md` |
| `ADR-xxx-<title>` | `repodoc/decisions/ADR-xxx-<title>.md` |
| `SPEC-xxx-<title>` | `repodoc/specs/SPEC-xxx-<title>.yaml` |
| `specs-index` | `repodoc/specs/index.md` |
| `research` | `repodoc/research/` |
| `knowledge` | `repodoc/knowledge/` |

Proposed and fully detailed specifications use the same `repodoc/specs/SPEC-xxx-<title>.yaml` files. Do not create a separate feature catalog: use `status: proposed` for work awaiting approval and enrich the same file as it matures.

`repodoc/specs/index.md` groups links to all SPEC files first by global implementation group and then by scope and order, as defined by the core protocol. It contains only navigation and sequencing metadata and must be updated atomically whenever a SPEC changes. `repodoc/index.md` links to this specialized index rather than listing individual SPECs.

Use this shape, creating one heading for every present group in ascending order and always keeping the final Unplanned section:

```markdown
# Specifications

## Group 1

Batch completed: `20261026-1430` — tag `batch/20261026-1430/completed`

### Scope: catalog
| Order | SPEC | Title | Platform | Type | Status | Updated |
|---|---|---|---|---|---|---|
| 1 | [SPEC-014](./SPEC-014-support-multi-backend-export.yaml) | Support multi-backend export | web | feature | ready | 2026-09-28 |

## Group 2

## Unplanned

### Scope: catalog
```

`repodoc/ontology.md` contains the canonical multi-platform naming table. Minimum structure:

```markdown
# Ontology

## Platforms and suffixes
| Identifier | Name | Suffix | Legacy aliases/prefixes |
|---|---|---|---|
| web | Web | web | frontend |
| ios | iOS | ios | apple-mobile |
| shared | Shared | shared | common |
```

A platform-specific project uses `<base-name>-<suffix>`, for example `shop-web` and `shop-ios`. Every SPEC `platform` value must resolve to a row in this table.

### Links

Connect documents to one another with relative links.

### Metadata

Metadata goes in a YAML front matter block at the top of the file:

```yaml
---
title: ...
updated: ...
related: [...]
status: ...
tag: [...]
---
```

`SPEC-xxx-<title>` files are plain YAML, not Markdown with front matter: see [Specifications](#specifications) in the core protocol for their schema.

### Project Git instructions

Resolve `custom_instructions` in `repodoc.yaml` first. It selects the implementation workflow and overrides the following default branch, PR, and integration rules, including when a coding agent was delegated from chat. Keep origin information for capabilities and reporting; apply any custom condition based on the actual local coding environment. `TARGET_BRANCH` is always `base_branch`; resolve `PARENT_BRANCH` and `BASE_COMMIT` from the selected workflow (`per-spec` or `batch-parent`, see [Implementation workflows](#implementation-workflows)).

### Write modes

Determine the mode from the environment that originated the work, not from the name of any delegated agent:

- **Local CLI** (Claude Code, Codex CLI, Copilot CLI, or equivalent launched by the user in the repository): edit files in the existing working tree and active branch. Do not create or switch branches, create commits, push, or open or update PRs. Preserve all unrelated changes, verify the result by rereading files and the local diff, and leave staging, commits, and integration to the user.
- **Remote chat** (ChatGPT Project, Claude Project, or a task delegated by that chat): use the persistent RepoDoc pull request described below. Delegating from chat to Codex remains chat mode and does not become CLI mode.

### Persistent pull request for chat

In chat mode, **do not modify the configured base branch directly.**

Use the GitHub PR number without leading zeros. Valid title:

```regex
^repodoc/[1-9][0-9]*-ProjectMemory$
```

Before writing, follow these steps in order:

1. **Find an open PR matching the title above.**
   - If exactly one matching PR exists, verify that it originates from and targets the configured base branch, then use its branch; stop on a mismatch.
   - If several exist, list them and ask the user which one to use.
   - If the only matching PR is closed or merged, treat it as nonexistent and move to step 2.
2. **If no open matching PR exists, create one:**
   - from the updated base branch configured in `repodoc.yaml`, create `repodoc/project-memory-<YYYYMMDD-HHMMSS>`;
   - open the PR with the provisional title `repodoc/pending-ProjectMemory`;
   - immediately rename the title to `repodoc/<PR_NUMBER>-ProjectMemory`.
3. **Check the write access of the active GitHub connector** (creating/modifying files and commits).
   - If the connector can write, proceed normally with document changes, commits, push, and PR updates.
   - If the connector cannot write, do not stop after preparing a patch and do not ask the user to apply it manually: start or use an alternative environment or agent connected to the repository with write access (for example a Codex task or equivalent), and complete the RepoDoc update autonomously with that environment.
   - If no environment with write access is available, do not create empty branches or PRs and do not pretend to write: state precisely which permission or tool is missing and ask for it to be enabled; once available, resume the workflow autonomously from where it stopped.
4. **Verify the real outcome of every operation** by rereading the actual state (commit, push, PR) through the connector or API, instead of trusting only the call's "success" return value.

Keep and reuse the same PR for subsequent updates, as long as it stays open.

**Do not merge the PR autonomously.**

### Chat commits

In chat mode, create small, coherent commits grouped by concept, for example:

```text
docs: record authentication decision
```

### Publishing specs as issues

Only when explicitly requested, for an approved `SPEC-xxx-<title>` file (`status: ready`, or `submitted` when updating an issue already published):

1. Check the write access of the active GitHub connector for issues (not just files/commits). If it cannot write, do not fake the publish: state precisely which permission is missing and ask for it to be enabled.
2. Resolve `relations.parent`, `relations.children`, and `relations.related` by looking up the `github.issue` of each referenced spec.
3. Create the issue (`gh issue create --title ... --body-file ... --label ... --assignee ... --milestone ...`), or update it with `gh issue edit` if `github.issue` is already set.
4. Set the parent/children relationship through GitHub's native sub-issues feature; render `relations.related` as a `Related: #...` list inside the issue body, since GitHub has no native non-hierarchical link type.
5. Write `github.issue` and `github.synced_at` back into the YAML file, set `publication: published` and the compatible `status: submitted` (keeping `approval: approved`), and update the SPEC entry in its group/scope in `repodoc/specs/index.md` in the same operation. In chat mode include everything in one persistent-PR commit; in CLI mode leave the updates in the working tree without creating a commit.
6. Verify the real outcome by rereading the issue through the connector or API, and report the created/updated issue links.

### Implementing specs as code

Use the repository's documented contribution conventions when they exist. Otherwise follow the effective workflow (`per-spec` or `batch-parent`) from [Implementation workflows](#implementation-workflows) with these GitHub conventions:

- resolve `TARGET_BRANCH` exclusively from `base_branch` in `repodoc.yaml`, and `PARENT_BRANCH` from the effective workflow;
- name branches `feature/batch-<BATCH_ID>` (the plan, and the parent in `batch-parent`), `feature/<lowercase-spec-id>-<title-slug>` per SPEC (for example `feature/spec-005-short-title`), and `review/batch-<BATCH_ID>`;
- follow `use_worktree` from the shared configuration: isolated worktree when true, dedicated branch in the current checkout when false, always preserving unrelated work;
- in `pull-request` mode, push and open a PR against `TARGET_BRANCH` from the branch the workflow integrates (each SPEC feature in `per-spec`, the batch parent in `batch-parent`), but do not merge it;
- in `direct-merge` mode, proceed only when the current request or `custom_instructions` explicitly authorizes direct merge; selection-wide authorization applies to the whole batch. Prefer a merge commit unless repository conventions say otherwise, then push and verify the remote target;
- before pushing to `TARGET_BRANCH`, inspect its deployment triggers and obtain any separately required authorization;
- after verified integration into `TARGET_BRANCH`, create the annotated completion tags (repository convention or `spec/<lowercase-spec-id>/completed`) and the batch tag `batch/<BATCH_ID>/completed` on the commits the workflow designates; never overwrite an existing tag, verify merges and tags remotely, and record the batch tag in each SPEC's `implementation.integration.batch_tag`, in the plan, and, if the batch corresponds to a delivery group, under that group's heading in `specs-index`;
- delete local or remote branches only when repository conventions or the user explicitly require cleanup, and only after verifying successful integration.

The persistent RepoDoc PR is not the implementation PR and must never be used as a code branch.

### RepoDoc agents

For this backend, the installer can copy dedicated agents that run parts of this protocol autonomously, each in the native format of the selected tool (Claude Code, Codex, GitHub Copilot):

- **Bootstrap** (`repodoc-bootstrap`): reads the repository, gathers only missing essential project facts one at a time, and creates the minimal initial memory using the active write mode.
- **Doctor** (`repodoc-doctor`): diagnoses installation, wrappers, agents, placeholders, links, indexes, and SPEC structure read-only, without changes or update checks.
- **Consistency check** (`repodoc-consistency-check`): audits the entire memory backend for contradictions, broken links, duplication, and stale status fields.
- **Close open point** (`repodoc-close-openpoint`): reads an `OPEN-xxx-<title>` and tries to resolve it by gathering evidence.
- **Synthesize specs** (`repodoc-synthesize-specs`): once a situation closes, records future work directly as minimal `SPEC-xxx-<title>.yaml` files with `status: proposed`.
- **Expand spec** (`repodoc-spec-expand` skill): enriches one existing draft or proposed SPEC in place, on the user's specific request.
- **Expand all specs** (`repodoc-expand-specs`): walks draft and proposed `SPEC-xxx-<title>.yaml` files and enriches each in place. The Claude Code template delegates each expansion to `repodoc-expand-spec-worker`; the Codex and Copilot templates currently apply the same procedure inline, one file at a time.
- **Implement specs** (`repodoc-implement-specs`): orchestrates one batch in the effective workflow, with a fresh scout, a fresh `repodoc-implement-spec-worker` per approved SPEC, and a fresh reviewer at each review boundary. It never writes implementation code itself.
- **Scout spec worker** (`repodoc-scout-spec-worker`): validates and plans one batch once, writing `repodoc/plans/<BATCH_ID>.md` on `feature/batch-<BATCH_ID>` before any code changes.
- **Implement spec worker** (`repodoc-implement-spec-worker`): verifies existing work and implements only missing scope for one assigned SPEC on its dedicated branch. It never integrates, tags, or updates RepoDoc state.
- **Review spec worker** (`repodoc-review-spec-worker`): independently reviews a batch's exact implementation commits read-only and returns structured per-SPEC blocking findings, observations, and evidence. A fresh reviewer is required after every changed commit.

Memory-changing agents and the expansion skill follow the CLI or chat mode defined above; `repodoc-doctor` always remains read-only. Implementation agents follow the separate dedicated code-branch flow.
