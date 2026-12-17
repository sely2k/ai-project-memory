# Persistent memory protocol

This is the protocol's single source of truth. Do not duplicate it elsewhere: the other files in this language package must only reference it.

This project uses an external backend as the **persistent memory and source of truth** for consolidated information. The configured backend's operating rules (where to write, how to organize, how to review) are described in [Memory backend](#memory-backend).

Chat is temporary working memory; the configured backend is persistent, structured, versioned memory.

## Shared runtime configuration

Before any RepoDoc operation, read `repodoc.yaml` at the repository root, including in directly invoked agents and skills. This is the single configuration for all tools, languages, orchestrators, implementers, and reviewers; do not create tool-specific copies. Reload it when changed and pass the effective settings and original configuration directory to delegated workers, including workers in worktrees. These are instructions interpreted by the coding agent, not an executable runtime or an Azure login script.

`repodoc.yaml` is a flat, versioned YAML mapping of agent options and a reference to a private local configuration file. Its comments are the canonical reference for purpose, type, default, and behavior: read and preserve them. Service data and secrets belong only in the external file, never in the versioned YAML or project memory. Add new service parameters with explanatory comments in that external file; do not duplicate a parameter catalog in this protocol. Pass only public settings and the resolved external path to workers, never private values.

### Project instructions and Git policy

Read `custom_instructions` in the versioned `repodoc.yaml` as project instructions, not merely as a comment or description. It is an optional multiline string; null, empty, or absent means the fallback defaults below. Reject other types before acting. Resolve the effective policy before any branch, PR, commit, merge, or push and pass it unchanged to every worker. Explicit current-session requests take precedence; otherwise custom instructions override conflicting Git/workflow directions in this protocol, the backend, wrappers, agents, and skills. Do not combine incompatible defaults with the selected workflow. Public custom instructions may authorize their specifically described merge/push operations for requested work; do not ask for that same authorization again per SPEC. They do not initiate unrequested code work or grant deployment/issue-publication authority merely by describing a Git workflow.

All branch names for the root base and final integration target come exclusively from `base_branch`. Resolve and record `TARGET_BRANCH` (that configured base), `PARENT_BRANCH` (the branch each SPEC feature starts from, defined by the effective implementation workflow), and the exact `BASE_COMMIT` on that parent before creating a feature. Preserve these in the plan/delegated context and verify them on resume. A missing/null/invalid configured base or an inconsistent parent is a blocker; never infer a branch from the current checkout or use a sibling feature as the parent. Respect `use_worktree` without changing the branch relationships.

Worker roles remain separate in every workflow: implementers do not merge or tag, reviewers and doctor remain read-only, and only the orchestrator performs authorized integration and tagging. For implementation, `custom_instructions` selects one of the named workflows in [Implementation workflows](#implementation-workflows) — `per-spec`, the fallback, or `batch-parent` — and may add project details, but never mixes their steps. Plan review follows `RUN_MODE` in both. For unspecified details use the fallback rules below.

Use literal YAML `true`/`false`, not strings or localized yes/no values. Reject duplicate keys, malformed YAML, and invalid types before dependent actions; report undocumented keys as warnings; parameters described by YAML comments are project configuration, not unknown keys merely because they are absent from this protocol. Stop dependent actions if a present configuration cannot be read. For settings other than `base_branch`, an explicit current-request override is temporary and must be passed to all workers; do not rewrite the file automatically. Generic configuration settings alone do not authorize actions; use explicit session or custom instructions for the described Git operations.

Resolve `local_config_path` on the coding agent’s machine: expand `~`, resolve relative paths from the original versioned configuration directory, and resolve symlinks. Verify that the real file is outside the repository and its worktrees before using it. Never fall back to a file inside Git, including an ignored file. Read only through a local process when the requested service operation needs it; parse it as YAML data, never execute it as shell code. Use its comments to interpret project-specific parameters. Keep values inside the local process performing the operation; never echo file contents, credentials, connection strings, or command lines containing secrets into tool output, prompts, reports, commits, or RepoDoc memory. Workers receive only the resolved path and access it locally. `repodoc-doctor` may check the path and its availability without reading private contents. Missing/null paths, unavailable files, malformed data, or required unset fields block dependent operations without inventing values or opening an interactive login. A remote chat/connector cannot read the machine’s external file: it must use an authorized coding-agent environment with local access or report the missing access; never request that secrets be pasted or copied into the repository. This configuration is an instruction for local coding agents, not an automatic login or deployment runtime.

`repodoc-doctor` checks this mapping, key types, and unknown keys read-only, without reading credential values or attempting login. A missing file in an older installation is a warning: reinstall to obtain the documented settings before dependent operations; missing parsers are `SKIP`, not successful validation. The installer creates the shared file once and always preserves an existing one, including when overwriting all other files.

## What to remember

Use chat freely for brainstorming, hypotheses, comparisons, and temporary reasoning.

When information becomes important and sufficiently established, record it in the configured backend. This includes:

* goals, requirements, and constraints;
* design and architecture decisions;
* technology choices and conventions;
* important domain knowledge;
* relevant configuration and procedures;
* useful research results;
* problems and their solutions;
* rejected alternatives when their rationale is worth retaining;
* open questions and future work;
* anything needed to resume the project correctly later.

Do not archive conversations automatically. **Extract the knowledge**, summarize it, and integrate it into existing documentation.

As a rule of thumb, information that may be useful in a few weeks to understand the project or make a decision should probably be recorded.

## Specification gathering

When the `project` document does not exist or is still a stub, before recording anything else gather the minimum project context by asking the missing questions, one at a time rather than as a single questionnaire:

1. problem or motivation: why the project exists;
2. goal: what it must do, broadly;
3. users and main use cases;
4. what is explicitly out of scope;
5. known constraints (technical, timeline, budget, compliance).

Record the answers in the `project` document as they emerge. Only after this framing is established does it make sense to break down individual requirements into REQs.

When a new requirement emerges during the conversation without acceptance criteria, ask how it will be verified as satisfied before creating the REQ. Do not request the entire template: ask only for the missing information needed to make the requirement verifiable.

This active gathering does not override the general rule against repeatedly interrupting the conversation (see [Automatic behavior](#automatic-behavior)): it applies only when the minimum project context or the acceptance criteria of a new requirement are missing.

## Document types

Adapt document types to what already exists. Do not create unnecessary documents or equivalent types.

* `README`: project overview;
* `AGENTS`: operational instructions only, without duplicating project knowledge;
* `index`: memory index;
* `project`: project context;
* `architecture`: architecture;
* `glossary`: terminology;
* `ontology`: project ontology, including the platform-to-naming-suffix map;
* `REQ-xxx-<title>`: requirements;
* `OPEN-xxx-<title>`: open questions;
* `ADR-xxx-<title>`: decisions;
* `SPEC-xxx-<title>`: specifications, including proposed work (one YAML file per spec, see [Specifications](#specifications));
* `specs-index`: the navigational index of every SPEC, grouped by ordered implementation group and then by scope, with lifecycle status visible on every entry;
* `research`: research;
* `knowledge`: stable, consolidated knowledge — not proposed or planned work, which belongs in `SPEC-xxx-<title>` files.

Create these documents only when needed. The concrete location of each type (file path, folder, or page) depends on the configured backend: see [Memory backend](#memory-backend).

## Linked knowledge base

Create focused, indexed documents connected to one another. Avoid oversized content, excessive fragmentation, and duplication; keep one primary source for each piece of information. The concrete linking mechanism depends on the configured backend.

## Ontology and multi-platform naming

When a project includes artifacts for one or more specific platforms, maintain a canonical map in the `ontology` document between every platform identifier and its naming suffix; it is mandatory for multi-platform projects. Every platform-specific project, module, or artifact must end with the registered suffix, using `<base-name>-<platform-suffix>` unless the repository already has an established convention. Do not invent local suffix variants or reuse one suffix for different platforms.

The ontology must distinguish at least the canonical identifier, display name, suffix, and any accepted legacy aliases or prefixes. If the repository calls a code a “prefix” even though it appears as a suffix in names, record that correspondence explicitly. SPECs identify their platform through the ontology's canonical identifier; shared artifacts use an explicit identifier such as `shared`, also mapped there.

## Metadata

When useful, `knowledge`, `decision`, and `research` documents may carry metadata with:
- `title`
- `updated`
- `related`
- `status` (`draft`, `active`, `deprecated`, or `superseded`).
- `tag`

`openpoint` documents use the same metadata, but with `status` (`open` or `resolved`). `SPEC-xxx-<title>` documents do not use this generic metadata: they follow the dedicated schema in [Specifications](#specifications).

Do not add unnecessary metadata. The concrete metadata syntax depends on the configured backend.

## Updating knowledge

Documentation should primarily describe the **current state**.

When a decision changes:

1. identify the affected documents;
2. update the current documentation;
3. create or update an ADR when needed;
4. update links and indexes.

Do not retain obsolete information in current documents merely to preserve history: **the configured backend keeps the history; documentation describes the current state.**

## ADRs

Create ADRs only for significant decisions. Heading: `# ADR-XXX - Title`. Minimum sections: `Status`, `Context`, `Decision`, `Rationale`, `Alternatives`, `Consequences`, `Related`.

If possible, link an ADR to one or more requirements.

## Requirements

Create a REQ for every requirement exposed. Heading: `# REQ-XXX - Title`.
Minimum sections:
* `Status`
* `Priority`
* `Context`
* `Related`
* `Description`
* `Acceptance Criteria`: a bullet list of verifiable conditions; use Given/When/Then only for complex behavior
* `Example` (if available)

If the requirement emerges without acceptance criteria, ask for them before creating the REQ (see [Specification gathering](#specification-gathering)).

## Open questions

Create an OPEN for questions not yet resolved. Heading: `# OPEN-XXX - Title`.
Minimum sections:
* `Status` (`open` or `resolved`)
* `Context`
* `Description`
* `Related`

When a question is resolved, update `Status` to `resolved`. If the resolution is a significant decision, create or update the corresponding ADR instead of leaving the knowledge only in the OPEN.

## Specifications

Create a `SPEC-xxx-<title>` YAML file as soon as proposed work is worth tracking. Do not keep preliminary specs in a separate feature list or catalog: the same file evolves from proposal to implementation-ready specification, preserving one identifier and one source of truth throughout its lifecycle.

A newly identified idea may start with only a summary, motivation, source documents, and `status: proposed`. Expand that same file in place as scope, tasks, and acceptance criteria become known. Never create a second document merely because the specification becomes more detailed.

When upgrading a repository that still has a legacy feature catalog, migrate every unique entry to a proposed SPEC file, preserve its original source links, and remove the catalog after verifying that no proposal was lost.

Unlike other document types, a spec is plain YAML, not Markdown with front matter. Minimum fields:

```yaml
id: SPEC-014
title: Support multi-backend export
status: proposed        # draft | proposed | ready | submitted | closed | needs-review | rejected | superseded
approval: pending       # pending | approved
publication: unpublished # unpublished | published
type: feature            # feature | bug | task | chore
scope: catalog            # canonical functional or technical scope
platform: web             # identifier defined in the project ontology
delivery:
  group: 1                # fully completed before the next group starts
  order: 2                # SPEC order within the group
labels: [backend, export]
assignees: []
milestone: null
summary: |
  High-level description of the proposed work.
motivation: |
  Why the work is worth considering and which source documents led to it.
sources:
  - ../decisions/ADR-003-multi-backend.md
body: null               # may be null for draft/proposed; required and complete for ready+
depends_on: []           # mandatory prerequisite SPEC ids; not informational links
relations:
  parent: null            # SPEC-xxx, maps to a GitHub sub-issue parent
  children: []             # SPEC-xxx list, maps to GitHub sub-issues
  related: []               # SPEC-xxx or #issue, non-hierarchical cross-reference
github:
  issue: null              # owner/repo#123, set once the issue exists
  synced_at: null
implementation:
  state: not_started     # not_started | partial | verified | completed | blocked
  branch: null
  checkpoint_commit: null
  spec_revision: null    # immutable blob/hash or commit identifying reviewed SPEC content
  checks: []             # command, commit, result, and optional evidence reference
  review: null           # reviewer, head_commit, verdict, cycle, findings reference
  blocker: null
  integration:
    target: null
    pull_request: null
    merge_commit: null
    tag: null              # annotated SPEC completion tag: finds the SPEC's code from its YAML
    batch_tag: null        # annotated end-of-batch tag, the same for every SPEC in the batch
closure:
  reason: null           # completed | cancelled | duplicate | obsolete | other
  note: null
updated: ...
```

Use statuses consistently:

* `draft`: the file is being authored and is not yet coherent enough for review;
* `proposed`: the work is a reviewable proposal but has not yet been approved as implementation-ready;
* `ready`: the proposal is approved and the scope, tasks, dependencies, and acceptance criteria are complete enough to implement;
* `submitted`: compatibility status for an approved spec published as a GitHub issue; it remains executable;
* `closed`: the work is no longer active; `closure.reason` distinguishes completed work from cancellation, duplication, obsolescence, or another reason;
* `needs-review`: code changed outside the reviewed implementation flow in a way that affects this SPEC, so it can no longer be trusted as `closed` until re-verified; also the initial status for a SPEC written to document code that already exists;
* `rejected`: the proposal was considered and declined;
* `superseded`: another SPEC replaced this one; reference the replacement in `relations.related`.

Moving a SPEC to `ready` requires both sufficient detail and explicit approval in the user request or consolidated project documentation. Expanding a SPEC does not by itself imply approval; keep it `proposed` when it is detailed but still awaiting a decision.

Approval, publication, execution, and closure are separate dimensions. New or migrated files record `approval` and `publication` explicitly while retaining the legacy `status` field for compatibility: `ready` means approved/unpublished and `submitted` means approved/published. Both are eligible for implementation. Publishing changes only `publication`, GitHub metadata, and the compatible status projection; it never revokes approval. `implementation.state` tracks delivery progress, and `closed` requires `closure.reason`; only `closure.reason: completed` proves successful completion. When migrating older files, infer only deterministic values (`ready` -> approved/unpublished, `submitted` -> approved/published); leave ambiguous closure reasons for review rather than guessing.

`depends_on` contains only mandatory prerequisite SPEC ids. `relations.related` remains an informational cross-reference and must never be promoted automatically. Dependencies must resolve, contain no self-reference or cycle, and agree with `delivery.group` and `delivery.order`: a prerequisite cannot be scheduled after its dependent. A contradiction blocks readiness or implementation.

Maintain one `specs-index` at the path defined by the configured backend. It is a navigation and sequencing projection, not another source of specification content. Organize every SPEC exactly once using this hierarchy:

1. **implementation group** (`delivery.group`), in ascending numeric order;
2. **scope** (`scope`), using a stable canonical identifier;
3. **order within the group** (`delivery.order`), ascending even across different scopes.

The group is a global execution barrier: all selected ready SPECs in group 1, regardless of scope, must be implemented and integrated (into `TARGET_BRANCH` in `per-spec`, into the batch parent in `batch-parent`) before code is generated for group 2, and so on. SPECs in the same group remain sequential unless parallel work is explicitly requested and dependency-compatible. `delivery.group` and `delivery.order` must be positive integers and the pair must be unique across the whole index; declared dependencies and delivery order must not conflict. SPECs that cannot yet be planned may use `null` values and belong in a final **Unplanned** section grouped by scope; they cannot become `ready` until scope, platform, group, and order are defined.

Each entry contains only the SPEC id linked to its canonical document, title, platform, type, compatible status, approval, publication, implementation state, group, order, and updated date. These fields remain visible but do not determine the index's primary grouping. Never copy summary, motivation, body, tasks, acceptance criteria, or checkpoint evidence into the index. Create the index with the first SPEC and update it whenever a projected field changes. If a batch corresponds to a delivery group (every not-yet-closed SPEC of the `delivery.group`, the others already `closed`), `specs-index` shows under that group's heading the line ``Batch completed: `<BATCH_ID>` — tag `batch/<BATCH_ID>/completed` `` (as in the backend example); it is the only checkpoint datum allowed in the index. The general memory `index` links to `specs-index`; it does not enumerate individual SPECs.

Reference other specs in `relations` by their `id`, so links stay valid before any issue exists. Resolve them to real issue numbers only when publishing, by looking up each referenced spec's `github.issue`.

Publishing a spec as a GitHub issue (or updating one already published) is **never automatic**: do it only on explicit request, and only for approved specs (`status: ready`, or `submitted` when updating an issue already published). When publishing:

1. resolve `relations.parent`, `relations.children`, and `relations.related` against the `github.issue` of the referenced specs; flag any still unresolved instead of guessing;
2. create or update the issue with `title`, `body`, `labels`, `assignees`, `milestone`;
3. set the parent/children relationship through GitHub's native sub-issues feature; render `related` as a cross-reference list inside the issue body, since GitHub has no native non-hierarchical link type;
4. write `github.issue` and `github.synced_at`, set `publication: published`, preserve `approval: approved`, project the compatible `status: submitted`, and update the index;
5. verify the real outcome by rereading the issue through the connector or API, and report which issues were created or updated, with links.

This publishing step is a real, externally visible action — it is not covered by the automatic documentation updates in [Limits](#limits); treat it like any other action visible to others.

## Implementing specifications

Implementing code from SPECs is never automatic. Start only on explicit request and only when `approval: approved`; compatible `ready` and `submitted` files both qualify. Keep each repository in an independent session.

`custom_instructions` selects one of the workflows below and may refine project details; the rules in this section apply wherever it is silent.

### Batches, plans, and branches

Group the SPECs selected for one implementation run into a **batch**, identified by `BATCH_ID` in `<YYYYMMDD>-<HHmm>` format (the run's own start date and time, e.g. `20261026-1430`). A batch may cover one SPEC or several; it is a unit of planning and review, not a new approval state, and it never encodes the included SPEC ids or ranges — the plan document does.

Before any code changes, a scouting pass produces exactly one reviewable low-level plan for the whole batch at `repodoc/plans/<BATCH_ID>.md`, committed to a dedicated `feature/batch-<BATCH_ID>` branch created from the up-to-date `TARGET_BRANCH`; its starting commit is `BATCH_BASE_COMMIT`. Validate `depends_on`, `relations.related`, `delivery.group`/`delivery.order`, and ontology-backed platform suffixes once for the entire batch here, not once per SPEC. For every SPEC in the batch, the plan also reconciles existing state (checkpoint, local/remote branch, PR/merge/tag) into the `absent`/`partial`/`satisfied`/`ambiguous` classification, and lists the concrete files and changes anticipated.

By default (`RUN_MODE: supervised`) do not start implementation until the plan branch exists and has been approved by an explicit go-ahead; publishing it is a real action visible to others, like any other. A request that explicitly authorizes running the batch unattended (for example to leave it running overnight, with nobody available to approve the plan) sets `RUN_MODE: unattended`: the orchestrator reports the plan and proceeds straight into implementation instead of pausing for review. Resolve `RUN_MODE`, the target, the workflow, and the integration policy before the scout runs — every clarifying question belongs before the batch starts, not partway through it. `unattended` only waives the plan-review pause; it never waives a genuine blocker the scout or a worker finds, and it never implies `direct-merge` — a `pull-request` batch run unattended still leaves every PR open for a human to merge.

Each SPEC keeps its own dedicated implementation branch, `feature/<lowercase-spec-id>-<title-slug>`, created from the `PARENT_BRANCH` the effective workflow defines, never from a sibling feature. Review happens on a dedicated `review/batch-<BATCH_ID>` branch at the boundary the workflow defines. A fix cycle for one SPEC's findings stays scoped to that SPEC's branch and triggers a re-review of only that changed diff, never a re-review of the whole batch.

### Implementation workflows

Every run follows exactly one named workflow. The current-session request or `custom_instructions` selects it by name; when neither does, use `per-spec`, the fallback. Never mix steps of the two. Both share every other rule in this section; they differ only in `PARENT_BRANCH`, the review boundary, where integration happens, and which commits receive tags.

`INTEGRATION_MODE` governs the step that reaches `TARGET_BRANCH` in either workflow. The default is `pull-request` (open a pull request and do not merge it). `direct-merge` is allowed only when the request or `custom_instructions` explicitly authorizes it; selection-wide authorization covers every SPEC and the batch without repeated prompts. The target is always the base branch configured in `repodoc.yaml`. Before pushing a target that triggers deployment, obtain any additional authorization required by repository policy.

#### `per-spec` (fallback)

* `PARENT_BRANCH` is `TARGET_BRANCH`: every feature starts from its up-to-date head. `feature/batch-<BATCH_ID>` carries only the plan.
* The batch runs in **waves**. A wave is the next run of SPECs, in validated order, whose `depends_on` prerequisites and earlier `delivery.group`s are already integrated into `TARGET_BRANCH`. Implement the wave, review it on `review/batch-<BATCH_ID>`, then integrate each passing SPEC into `TARGET_BRANCH` individually, preserving its boundary with a merge commit unless conventions differ.
* In `pull-request` mode open/update one PR per SPEC. When the next wave depends on an unmerged PR, stop in a waiting state, report the open PRs, and resume from the checkpoint once they are merged (in both run modes). Never start a dependent SPEC from an unmerged feature. In `direct-merge` mode continue with the next wave once the integration is verified.
* A SPEC blocked at review does not hold back SPECs that already passed, unless later work depends on it.
* Tags: each SPEC's completion tag goes on its merge commit in `TARGET_BRANCH`; the batch tag goes on the merge commit of the last SPEC integrated into `TARGET_BRANCH`.

#### `batch-parent`

* `PARENT_BRANCH` is `feature/batch-<BATCH_ID>`, the plan branch. Every SPEC feature starts from the parent's up-to-date head.
* After the worker's checks pass and the orchestrator verifies them, the orchestrator merges the feature into the parent with a merge commit and verifies the parent before starting the next SPEC. Dependencies are satisfied on the parent, so there are no waves and no pauses between SPECs. A merge into the parent is intermediate work, never completion.
* Once every SPEC is on the parent, review the aggregate batch on `review/batch-<BATCH_ID>`, from `BATCH_BASE_COMMIT` to `BATCH_HEAD_COMMIT` (the parent head), together with each SPEC's own base and head. A fix goes on that SPEC's feature branch, is merged into the parent again, is rechecked there, and is re-reviewed for that SPEC only; the new parent head becomes `BATCH_HEAD_COMMIT`.
* The batch is all-or-nothing. Integrate the parent into `TARGET_BRANCH` only when every SPEC passes review and the aggregate checks pass: with a merge commit in `direct-merge` mode, or through one PR from the parent to `TARGET_BRANCH` in `pull-request` mode, pausing until it is merged. A blocked or partial batch is never integrated into `TARGET_BRANCH`; keep the parent, features, and checkpoints.
* Tags, created only after the final integration is verified remotely: each SPEC's completion tag goes on its merge commit into the parent (reachable from `TARGET_BRANCH`, so it still identifies that SPEC's code); the batch tag goes on the merge commit of the parent into `TARGET_BRANCH`.

### Keeping SPECs small

Keep each SPEC small enough for one fresh worker to implement in a single pass: a handful of files, one coherent change. When implementing reveals that the real scope is substantially larger than planned — a distinct component, or an infrastructure piece that a pipeline depends on and makes sense to build together with it — stop and report it as a new SPEC to create by hand, linked through `relations.parent`/`relations.children`, rather than silently expanding the current SPEC or the batch plan. Decomposing proposed work into such parent/child SPECs is always a human decision; no agent creates one unprompted.

Within that scope, favor minimal, single-responsibility changes: touch only what the SPEC requires, keep functions and classes small and focused, and avoid unrelated refactors. The reviewer checks for this alongside correctness.

### Checkpoints, review, and completion

Tasks and subtasks in the SPEC are the canonical functional plan. Do not duplicate them elsewhere. The `implementation` block is only a resumability checkpoint, owned by the orchestrator and updated in the active RepoDoc write mode after every meaningful step, not by the implementation worker on its code branch. It records at least branch, checkpoint commit, SPEC revision, checks and results tied to a commit, independent review, blocker, and PR/merge/tag references. Checkboxes alone are not evidence. `partial` means unfinished work, `verified` means implementation and review passed but integration into `TARGET_BRANCH` is not verified, and `completed` requires verified integration into `TARGET_BRANCH`.

Before changing code, compare the SPEC with existing implementation and tests; the batch plan already carries this classification, so reuse it instead of recomputing it per SPEC. Implement only gaps. Already-satisfied work receives evidence and required checks without artificial changes or commits. On resume, reconcile the SPEC revision, checkpoint, code, local and remote Git/PR/tag state; reuse matching evidence and repeat checks invalidated by later changes. This makes interruption between merge, tag, and memory update idempotent.

For multiple SPECs, resolve and order them by mandatory `depends_on`, then `delivery.group` and `delivery.order`; stop on missing dependencies, cycles, contradictions, or ambiguity. Process one SPEC at a time from the `PARENT_BRANCH` the effective workflow defines, and stop at the first blocker. Use a dedicated branch and a fresh isolated implementation worker for each SPEC. At the workflow's review boundary, launch a fresh `repodoc-review-spec-worker` for the exact commits on `review/batch-<BATCH_ID>`. The reviewer is read-only and checks acceptance coverage, correctness/regressions, architecture/dependency boundaries, tests, SPEC-size and single-responsibility drift, and unrelated changes, returning blocking findings, observations, and verifiable references per SPEC.

Blocking findings return to the implementer of the affected SPEC; affected checks run again and the changed commit receives a new independent review scoped to that SPEC. The review-cycle limit is `max_review_cycles` in `repodoc.yaml` (`MAX_REVIEW_CYCLES`, default 3 per SPEC). At the limit preserve the branch and checkpoint and report the blocker.

Completion requires verified integration into `TARGET_BRANCH`: run the required checks on the integrated target, push and verify the remote merge, then create and push an annotated completion tag on the commit the effective workflow designates. Use repository naming, otherwise `spec/<lowercase-spec-id>/completed`. Never overwrite, move, force, or reuse an existing tag; verify it remotely. A completion tag identifies SPEC completion, not a release or deployment; record it in `implementation.integration.tag` so the SPEC's code can be found from its YAML. Only then set `implementation.state: completed`, record merge/tag, set `closure.reason: completed` and compatible `status: closed`, and update the index. Never discard unrelated work or claim an end-to-end proof from static template checks.

Once every SPEC in the batch is integrated into `TARGET_BRANCH`, verified, and tagged, create and push an annotated batch tag `batch/<BATCH_ID>/completed` on the commit the effective workflow designates. Never overwrite, move, force, or reuse a tag; verify it remotely: a conflict is a blocker. Record it in `implementation.integration.batch_tag` of every SPEC in the batch and in the plan `repodoc/plans/<BATCH_ID>.md`; if the batch corresponds to a group, also in `specs-index`. A blocked or partial batch gets no batch tag, and SPECs already integrated keep their own tag. Like the SPEC tag, it identifies completion, not a release or deployment.

## Code changes outside the SPEC workflow

Code can change directly, without going through `repodoc-implement-specs` ("vibe coding") — RepoDoc never requires every change to start from a SPEC. But a direct change still has to stay consistent with whatever SPECs already describe that area of the code, so check this before treating the change as done, regardless of which assistant or workflow made it:

1. Identify whether the change falls within the `scope` of an existing SPEC, by file paths, named tasks, or clear topical overlap.
2. If it does, and that SPEC's compatible `status` is `closed`: move it back to `needs-review` and set `implementation.state: partial`. The direct change invalidated what the SPEC recorded as implemented and verified; keep its merge/tag history, but it can no longer be trusted as `closed` until it is re-verified.
3. If the change introduces new, SPEC-worthy work with no existing SPEC at all: create one, but skip `draft`, `proposed`, and `ready` — start it directly at `needs-review`. The code already exists; what is missing is verification, not a plan.
4. Stop at `needs-review`. Do not review the change yourself in this step, and do not leave a SPEC `closed` once you know its code no longer matches what was recorded. `needs-review` only makes the SPEC eligible for review; running one against it (for example a `repodoc-review-spec-worker` pass) is a separate, explicit step.

`needs-review` is a SPEC status like any other: it belongs in `repodoc/specs/index.md`, and `repodoc-consistency-check` and `repodoc-doctor` both report it instead of ignoring it.

## Consultation order

For questions about project state, consult the configured memory backend first. Reliability order:

1. consolidated documentation in the backend;
2. the current conversation;
3. memory of previous conversations.

If the current conversation conflicts with the documentation, verify that it represents a new decision before updating the backend.

## Memory backend

This project uses **a single backend** as persistent memory. The configured backend's specific operating rules follow from here.

## Automatic behavior

The user does not need to request a memory update each time.

When clearly established and relevant knowledge emerges:

1. consult the existing documentation;
2. determine where to record it;
3. prefer updating an existing document;
4. create a new document only when necessary;
5. update relevant indexes and links;
6. check that the content you are about to write is consistent with the existing documentation; if you find an inconsistency (conflicting data, contradictory decisions, different terminology), flag it explicitly and ask how to resolve it before saving;
7. save the update following the configured backend's rules;
8. briefly report what was recorded.

Do not repeatedly interrupt the conversation to ask whether each item should be saved. Distinguish temporary brainstorming from established knowledge autonomously.

## Limits

You may automatically modify only **project documentation and memory**. Code, infrastructure, pipelines, dependencies, databases, operational configuration, scripts, and other executable artifacts require an explicit request.

This autonomy applies exclusively to automatic project-memory and documentation updates managed by RepoDoc. It does not extend to every kind of project change and does not authorize autonomous changes to code, infrastructure, pipelines, dependencies, databases, configuration, scripts, or other executable artifacts, regardless of the configured backend.

## Goal

Maintain reliable, concise, current, versioned, linked memory. **Chat is for thinking; the configured backend is for remembering; history stays preserved; the backend's review flow keeps memory evolving.**
