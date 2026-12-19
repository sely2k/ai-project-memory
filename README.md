# AI Project Memory

AI Project Memory is a bilingual, repository-backed memory protocol for ChatGPT Projects, Claude Projects, Claude Code, OpenAI Codex, and GitHub Copilot.

It gives AI assistants one versioned source of truth for established project knowledge. Conversations remain temporary working memory, while decisions, requirements, research, architecture, open questions, and durable context are consolidated in GitHub. Local CLI tools leave changes in the active working tree; remote chat tools use one persistent pull request.

## What this repository provides

- Italian and English versions of the memory protocol.
- Project instructions for ChatGPT and Claude.
- Repository instruction wrappers for Claude Code, Codex, and GitHub Copilot.
- RepoDoc agents for Claude Code, Codex, and GitHub Copilot: guided bootstrap, diagnostics, consistency, SPEC workflows, plus an implementation orchestrator, a batch scout/planner, an isolated implementer, and an independent read-only reviewer. Approved SPECs are grouped into a planned, reviewable batch and implemented sequentially with fresh workers per SPEC.
- An interactive installer that places each file in the location expected by the selected tools.

The language packages are under [`src/it/`](src/it/INSTALLATION.md) and [`src/en/`](src/en/INSTALLATION.md). Each `INSTALLATION.md` contains the complete source-to-target file mapping.

Both installers use the [component catalog](src/shared/catalog.json) in `src/shared/`. When developing RepoDoc itself, edit the templates under `src/` and keep project memory in the top-level `repodoc/` directory.

## Quick install with uv

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), open a terminal in the repository you want to configure, and run:

```sh
uv run https://raw.githubusercontent.com/sely2k/ai-project-memory/main/install.py
```

The command downloads the installer directly from the repository through GitHub Raw.

The installer asks for:

1. Italian or English;
2. the GitHub repository used as persistent memory (detected from `origin` when available; a bare repository name is automatically prefixed with the default owner `sely2k`);
3. ChatGPT Project, Claude Project, Claude Code, Codex, GitHub Copilot, or any combination through an interactive checkbox menu.

Use the arrow keys to navigate, Space to select or deselect a tool, and Enter to confirm. All available tools are selected by default.

It always installs the shared protocol and then the files required by the selected tools. ChatGPT Project and Claude Project instructions are generated as ready-to-paste files with repository placeholders and related setup notes already updated. Existing `AGENTS.md`, `.claude/CLAUDE.md`, and `.github/copilot-instructions.md` files are preserved: the installer adds or updates only a delimited RepoDoc-managed block. For other existing files, choose whether to skip them, overwrite them, or overwrite them and all following files.

After installation, ask the selected assistant to `Initialize RepoDoc for this project` to run the guided `repodoc-bootstrap` flow. Run `repodoc-doctor` whenever you want a read-only diagnosis of the local installation and document structure; it never changes files or checks for available updates.

The source repository and branch are configured near the top of [`install.py`](install.py):

```python
SOURCE_REPOSITORY = "https://github.com/sely2k/ai-project-memory"
SOURCE_BRANCH = "main"
SOURCE_DIR = "src"
```

Change these values if you publish the templates under another repository or branch. The templates and the catalog must sit under `SOURCE_DIR` in that repository.

## Local installation

Clone this repository, change to the target repository, and run the installer by absolute or relative path:

```sh
git clone https://github.com/sely2k/ai-project-memory.git
cd /path/to/target-repository
uv run /path/to/ai-project-memory/install.py
```

The installer looks for each file under `src/` next to `install.py`. It downloads missing files from the same path in `SOURCE_REPOSITORY`.

## Installed layout

Selecting all tools produces:

```text
<target-repository>/
├── .claude/
│   ├── CLAUDE.md
│   ├── agents/                          # memory agents plus implementation orchestrator, scout, implementer, and reviewer
│   └── skills/repodoc-spec-expand/SKILL.md
├── .codex/agents/                       # memory agents plus the implement-specs orchestrator, scout, implement, and review workers
├── .github/
│   ├── copilot-instructions.md
│   └── agents/                          # memory agents plus the implement-specs orchestrator, scout, implement, and review workers
├── .agents/skills/repodoc-spec-expand/SKILL.md   # shared discovery path for Codex and Copilot CLI
├── repodoc.yaml                         # shared settings for every tool and agent
├── repodoc/
│   ├── memory-protocol.md
│   ├── chatgpt-instruction.md
│   └── claude-chat-instruction.md
└── AGENTS.md
```

Paste `repodoc/chatgpt-instruction.md` and `repodoc/claude-chat-instruction.md` into the corresponding project settings. These files are installation artifacts for manual use; the applications do not read them directly from the repository. They live under `repodoc/` specifically so Codex CLI, GitHub Copilot, and Claude Code never pick them up as instructions: those tools only read `AGENTS.md`, `.github/copilot-instructions.md`, and `CLAUDE.md`/`.claude/CLAUDE.md` respectively.

The `.claude/agents/`, `.codex/agents/`, `.github/agents/`, and `.agents/skills/` files are installed for their selected tools. All tools resolve `custom_instructions` before Git operations. With the installed template, a local coding agent creates SPEC documents on the configured base without a PR, implements each SPEC on a feature branched from the batch parent, merges it into that parent after worker checks, and integrates/pushes the reviewed batch to the configured base. When no custom policy applies, CLI memory work stays in the active working tree and chat memory work uses the persistent RepoDoc PR. Each agent runs in the native format of its tool: Claude Code subagents (`.claude/agents/*.md`), Codex custom agents (`.codex/agents/*.toml`), and Copilot custom agents (`.github/agents/*.agent.md`).

## Shared configuration

RepoDoc installs one language-independent `repodoc.yaml` at the target repository root from [`src/shared/repodoc.yaml`](src/shared/repodoc.yaml). Every tool, agent, and skill reads it through the shared protocol. The installer always preserves an existing configuration, even when overwriting all other files. Re-run the installer to update the protocol and all selected agents/skills as well.

The versioned file holds agent options and the path to one private YAML outside the repository. Each parameter is explained in the YAML comments, which agents must read along with the values.

Example `repodoc.yaml` for a Linux coding agent:

```yaml
exclude_ui_tests: true
local_config_path: ~/.config/repodoc/project.yaml
base_branch: null  # set the project base branch before implementation
use_worktree: false
max_review_cycles: 3
```

The external file contains the actual project data: Azure App ID, client secret, tenant, subscription, resource ID, SQL server, database, connection string, and any other locally required settings. Copy the empty [`src/shared/local-config.example.yaml`](src/shared/local-config.example.yaml) outside the repository before filling it in, and point `local_config_path` at that copy. The installer does not create or populate a private file automatically and preserves an existing `repodoc.yaml`; move any service data from an older configuration to the external file yourself.

A local coding agent uses the external data through local processes only when needed. It passes only the resolved file path to workers, never the private values, and must not echo them into output, prompts, reports, or memory. Remote chats/connectors cannot access the machine's external file; operations requiring it need a coding-agent environment with local access. Keep the populated file outside the repository and its worktrees, including outside ignored directories. The starting branch and integration target still come exclusively from `base_branch` in the versioned YAML. This is agent-interpreted configuration, not an automatic login or deployment runtime.

`custom_instructions` is a public multiline YAML string for project rules. It is read and delegated as actual instructions and overrides conflicting default Git/workflow rules in the protocol, wrappers, agents, and skills. For implementation it selects one of the two named workflows defined in the protocol: `per-spec`, the fallback, where each SPEC branches from and integrates into `base_branch` individually (through a PR unless direct merge is authorized); or `batch-parent`, where each SPEC branches from and merges into `feature/batch-<BATCH_ID>` and the independently reviewed batch is integrated into `base_branch` all at once. The installed template selects `batch-parent` with direct merge and push, and creates new SPECs on the configured base without PRs. The orchestrator performs integration; workers never merge, and reviewers/doctor stay read-only. Merges into the batch parent are not completion: review, final integration, remote verification, and tags are still required.

Edit the text in `custom_instructions: |` to change those project rules without editing the protocol. Set it to `null` or an empty string to use fallback defaults. Specific merge/push instructions are standing project authorization for requested work; a current-session instruction can override them. The file stays versioned, so custom instructions must contain no secrets. An existing `repodoc.yaml` is preserved on upgrade: add new fields such as `custom_instructions` and `max_review_cycles` manually.

## Using the RepoDoc agents

Once installed, each agent is just a normal custom agent (or skill) for its tool: describe what you want and the tool matches your request against the agent's `description`, or reference it by its `name` directly if your tool version supports explicit selection. None of them ever publishes a GitHub issue on its own — turning a `status: ready` spec into an actual issue is a separate, explicit step described in the backend's ["Publishing specs as issues"](src/en/repodoc/backends/github.md#publishing-specs-as-issues) section, only ever run on request.

| Agent | Run it when... | What it does |
|---|---|---|
| `repodoc-bootstrap` | immediately after installation, or when the project memory is still missing its basic context | Inspects existing repository evidence, asks only for missing context one question at a time, then creates the minimal initial memory using the active write mode. |
| `repodoc-doctor` | after installation or whenever the local RepoDoc structure may be incomplete or damaged | Checks versions, managed wrappers, agent formats, placeholders, links, indexes, and SPEC structure read-only; it reports remediation without changing anything or looking for updates. |
| `repodoc-consistency-check` | before integrating RepoDoc changes, or after a batch of doc edits | Audits the whole `repodoc/` memory backend for broken links, one-way cross-references, stale statuses, and duplicated sources of truth; fixes unambiguous issues and flags the rest for a decision. |
| `repodoc-close-openpoint` | you want to push one specific `OPEN-xxx-<title>` forward | Gathers evidence from linked documents (and, read-only, from the code) and either resolves it — creating or updating an ADR when it is a real decision — or updates it with what is still missing. |
| `repodoc-synthesize-specs` | right after closing a situation (a resolved OPEN, a new ADR, a completed batch of REQs) | Scans what that closure implies and records newly visible future work directly as minimal `SPEC-xxx-<title>.yaml` proposals with `status: proposed`. |
| `repodoc-spec-expand` (skill) | you want to detail **one** draft or proposed SPEC | Enriches the existing YAML in place with scope, ordered tasks, atomic subtasks, acceptance criteria, and relations. Expansion does not imply approval. |
| `repodoc-expand-specs` | you want to expand all or several draft/proposed SPECs in one pass | Processes the selected YAML files sequentially in the active write mode. On Claude Code it hands off each file to `repodoc-expand-spec-worker`; on Codex and Copilot it runs the same steps inline. |
| `repodoc-expand-spec-worker` (Claude Code only) | never directly | Internal sub-agent that `repodoc-expand-specs` spawns once per SPEC via the Task tool, so each expansion starts from a clean context and they never run in parallel on the same branch. |
| `repodoc-implement-specs` | you want to implement one or more approved SPECs | Groups the selection into one batch, launches a fresh scout to plan and validate it once, then a fresh implementer per SPEC and a batch-wide independent reviewer, coordinating verified integration and completion tags. |
| `repodoc-scout-spec-worker` | never directly | Plans one batch once: validates dependencies/ontology/delivery and reconciles each SPEC's state, then writes one reviewable plan on a dedicated batch branch before any code changes. |
| `repodoc-implement-spec-worker` | never directly | Verifies and implements only missing scope for one SPEC on a dedicated branch, following its batch's reviewed plan; it does not merge, tag, review, or edit RepoDoc state. |
| `repodoc-review-spec-worker` | never directly | Independently reviews a batch's exact implementation commits (one or more SPECs) read-only and returns structured per-SPEC blockers, observations, and evidence. |

The compatible SPEC status lifecycle remains `draft → proposed → ready → submitted → closed`, with `rejected` and `superseded` alternatives. RepoDoc 1.11 separates `approval`, `publication`, `implementation.state`, and `closure.reason`: publishing an approved SPEC does not make it non-executable, and only a verified integration is `completed`.

`repodoc/specs/index.md` provides the overview that the old catalog used to provide without duplicating specification content. It lists every SPEC once, grouped first by global implementation group and then by scope and order. A group is an execution barrier: group 1 must be integrated before code generation starts for group 2. Lifecycle status remains visible on each entry; `repodoc/index.md` links to this specialized index.

Multi-platform repositories keep `repodoc/ontology.md` as the canonical map from platform identifiers to project-name suffixes. Platform-specific projects use `<base-name>-<platform-suffix>`, and each SPEC references the canonical platform identifier.

Integration follows the effective `custom_instructions` or current-session request. The installed template authorizes a reviewed batch merge and push without PRs; when neither supplies a policy, the fallback is the `per-spec` workflow with one unmerged pull request per SPEC, pausing before any SPEC that depends on an unmerged one. Authorization is not requested again per SPEC. Each verified integration receives annotated completion tags, following repository naming or `spec/<spec-id>/completed`, without overwriting existing tags.

Since 1.12, every implementation run groups its selected SPECs into one **batch** (`BATCH_ID`, `<YYYYMMDD>-<HHmm>`). A fresh scout plans and validates the whole batch once, writing a reviewable plan to `repodoc/plans/<BATCH_ID>.md` on `feature/batch-<BATCH_ID>`; only after that plan is reviewed does per-SPEC implementation start. With the installed custom policy, dependencies are integrated and verified on the batch parent before dependent features start; the configured base receives only the completed, independently reviewed batch. Each SPEC still gets its own `feature/<spec-id>-<title-slug>` branch, but review happens once for the whole batch on `review/batch-<BATCH_ID>`, with fix cycles scoped to the one SPEC that needs them.

### Implementing a SPEC train

Invoke `repodoc-implement-specs` with an explicit list or an unambiguous selector. Use SPEC `scope`, `delivery.group`, and `delivery.order` for the delivery sequence; labels and milestones remain optional classification metadata.

```text
Implement SPEC-001 through SPEC-005 sequentially as one batch. Use a fresh scout to plan it, a fresh implementation worker per SPEC, and a fresh independent reviewer for the batch.
Use the base branch configured in repodoc.yaml.
Integration mode: direct-merge.
Review the batch's plan with me before implementing, run tests and review independently, fix findings, integrate the verified batch, and create the annotated completion tags. Stop on the first blocker.
```

The base branch and project workflow are read from `repodoc.yaml`; the prompt needs an integration mode only when overriding that workflow. The agent reads the canonical SPEC files, so the prompt never needs to copy their titles, paths, tasks, or acceptance criteria.

## Upgrading existing installations to 1.11

Re-run the installer and allow it to overwrite RepoDoc-owned agent/protocol files while preserving managed wrapper content. Existing SPECs remain compatible. Migrate them incrementally: add `approval` and `publication`; add `depends_on: []` without copying `relations.related`; initialize the `implementation` checkpoint; and add `closure.reason` only when the historical reason is known. Deterministic mappings are `ready` → approved/unpublished and `submitted` → approved/published. Do not guess why an older `closed` SPEC was closed.

## Upgrading existing installations to 1.12

Re-run the installer and allow it to overwrite RepoDoc-owned agent/protocol files. No SPEC migration is required: `BATCH_ID`, plans, and the new batch/review branches are generated per run, not stored in SPEC files. The only new agent is `repodoc-scout-spec-worker` (Claude Code only needs the install step; Codex and Copilot CLI pick it up from their own agent directories). SPECs should stay small enough for one implementation worker to finish in a single pass; split an oversized one into parent/child SPECs by hand (`relations.parent`/`relations.children`) before implementing it.

## Upgrading existing installations to 1.13

Re-run the installer to pick up the new `needs-review` SPEC status and the updated `repodoc-consistency-check`/`repodoc-doctor` agents. No SPEC migration is required; the status only applies going forward. RepoDoc does not require every code change to start from a SPEC — direct ("vibe coded") changes are allowed — but they must stay consistent with existing SPECs: a change affecting a `closed` SPEC moves it back to `needs-review` (not re-opened as `ready`), and genuinely new work gets a SPEC created directly at `needs-review` instead of `draft`/`proposed`/`ready`, since the code already exists and what is missing is verification. `repodoc-consistency-check` applies this demotion as an unambiguous fix; `repodoc-doctor` only reports it. Reviewing a `needs-review` SPEC (for example with `repodoc-review-spec-worker`) is a separate, explicit step not covered by this release.

## Upgrading existing installations to 1.14

Re-run the installer to pick up the updated `repodoc-implement-specs`. It now resolves everything up front — the batch selection, target, integration mode, and a new `RUN_MODE` — before launching the scout, instead of asking mid-run. `RUN_MODE` defaults to `supervised` (the batch's plan still pauses for review, as before 1.14). Say so explicitly (e.g. "run this batch overnight," "don't stop for review") to set `RUN_MODE: unattended`: the orchestrator reports the plan and proceeds straight into implementation without waiting for approval. Unattended only waives that pause — it never waives a genuine blocker the scout or a worker finds, and it never implies `direct-merge`; an unattended `pull-request` run still leaves every PR open for a human to merge, so pair it with explicit `direct-merge` authorization if you want the batch fully done by morning.

## Upgrading existing installations to 1.15

Re-run the installer to pick up the updated protocol and `repodoc-implement-specs`. Besides the per-SPEC completion tag (`spec/<spec-id>/completed`, recorded in `implementation.integration.tag` so a SPEC's code can be found from its YAML), the orchestrator now creates an annotated batch tag `batch/<BATCH_ID>/completed` on the merge commit of the last integrated SPEC once every SPEC of the batch is integrated, verified, and tagged. It is recorded in the new `implementation.integration.batch_tag` field of each SPEC in the batch and in the batch plan; when the batch corresponds to a delivery group, `repodoc/specs/index.md` also shows `Batch completed: <BATCH_ID> — tag batch/<BATCH_ID>/completed` under that group's heading. A blocked or partial batch gets no batch tag. No migration is required: `batch_tag` is simply absent/`null` on SPECs closed before 1.15.

## Upgrading existing installations to 1.16

Re-run the installer to update the protocol and all selected agents/skills and install `repodoc.yaml` once. Existing configuration is preserved. Set `base_branch` explicitly and `local_config_path` to a private YAML outside the repository containing the project’s Azure/SQL data and credentials. Use the empty example linked above; never put populated service configuration in Git. Parameter descriptions live in the YAML comments. Use `custom_instructions` to choose the `per-spec` or `batch-parent` implementation workflow and define branch/merge/PR policies without modifying the protocol; `max_review_cycles` sets the review/fix limit per SPEC. The template creates SPECs on the configured base without PRs, merges implementation features into their batch parent, and merges/pushes the reviewed batch into the configured base, retaining supervised/unattended modes and completion tags.

## Upgrading to 1.17 (not backward compatible with 1.16 and earlier)

The templates, the shared configuration, and the component catalog moved under `src/` (`src/en/`, `src/it/`, `src/shared/`). Installers from 1.16 and earlier download from the old paths and no longer work against this repository: always run the current `install.py`, either from a fresh clone or through the `uv run` URL above. Installed files and destinations are unchanged, and an existing `repodoc.yaml` is still preserved.

## Development

Edit the templates under `src/`. Run the tests from the repository root with Python 3.11 or newer:

```bash
uv run --no-project --python 3.12 --with "questionary>=2.1,<3" python -m unittest discover -s tests -t .
```
