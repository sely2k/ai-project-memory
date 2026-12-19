# Instruction file mapping

This language package contains the English templates to deploy into a target repository. Preserve filename casing exactly.

## Memory backend

GitHub is the supported memory backend. `install.py` composes `src/en/repodoc/memory-protocol-core.md` with `src/en/repodoc/backends/github.md`, substitutes `GITHUB_REPOSITORY: <owner>/<repo>`, and writes the result to `repodoc/memory-protocol.md`.

| Tool | Source file | Target path | Installation |
|---|---|---|---|
| Shared configuration | `src/shared/repodoc.yaml` (language-independent) | `repodoc.yaml` | Installed once for all tools; existing configuration is always preserved. |
| Shared protocol | `src/en/repodoc/memory-protocol-core.md` + `src/en/repodoc/backends/github.md` | `repodoc/memory-protocol.md` | The installer composes both files and substitutes the GitHub repository. Every CLI wrapper references the resulting file. |
| Claude Code | `src/en/claude-code/CLAUDE.md` | `.claude/CLAUDE.md` | Create `.claude/` if needed. |
| OpenAI Codex CLI | `src/en/codex/AGENTS.md` | `AGENTS.md` | Copy to the repository root. |
| GitHub Copilot | `src/en/copilot/copilot-instructions.md` | `.github/copilot-instructions.md` | Create `.github/` if needed. |
| ChatGPT Project | `src/en/chatgpt/instruction.md` | `repodoc/chatgpt-instruction.md` | The installer replaces `<owner>/<repo>`; then paste the content into Project instructions. |
| Claude Project | `src/en/claude/instruction.md` | `repodoc/claude-chat-instruction.md` | The installer replaces `<owner>/<repo>`; then paste the content into Project Instructions. |

### RepoDoc agents

Besides the base instructions file, for each selected tool the installer also copies the dedicated agents defined in `install.py` (`AGENT_FILES`) and the spec-expansion skill (`SKILL_FILE`/`SKILL_DESTINATIONS`). From a CLI, memory agents edit the active working tree without creating branches, commits, pushes, or PRs; from chat they use the persistent PR. `repodoc-doctor` is always read-only, while implementation agents retain their dedicated code-branch flow.

| Tool | Source file | Target path in the target repository |
|---|---|---|
| Claude Code | `src/en/claude-code/agents/bootstrap.md` | `.claude/agents/repodoc-bootstrap.md` |
| Claude Code | `src/en/claude-code/agents/doctor.md` | `.claude/agents/repodoc-doctor.md` |
| Claude Code | `src/en/claude-code/agents/consistency-check.md` | `.claude/agents/repodoc-consistency-check.md` |
| Claude Code | `src/en/claude-code/agents/close-openpoint.md` | `.claude/agents/repodoc-close-openpoint.md` |
| Claude Code | `src/en/claude-code/agents/synthesize-specs.md` | `.claude/agents/repodoc-synthesize-specs.md` |
| Claude Code | `src/en/claude-code/agents/expand-specs.md` | `.claude/agents/repodoc-expand-specs.md` |
| Claude Code | `src/en/claude-code/agents/expand-spec-worker.md` | `.claude/agents/repodoc-expand-spec-worker.md` |
| Claude Code | `src/en/claude-code/agents/implement-specs.md` | `.claude/agents/repodoc-implement-specs.md` |
| Claude Code | `src/en/claude-code/agents/implement-spec-worker.md` | `.claude/agents/repodoc-implement-spec-worker.md` |
| Claude Code | `src/en/claude-code/agents/scout-spec-worker.md` | `.claude/agents/repodoc-scout-spec-worker.md` |
| Claude Code | `src/en/claude-code/agents/review-spec-worker.md` | `.claude/agents/repodoc-review-spec-worker.md` |
| Claude Code | `src/en/skills/spec-expand/SKILL.md` | `.claude/skills/repodoc-spec-expand/SKILL.md` |
| OpenAI Codex CLI | `src/en/codex/agents/bootstrap.toml` | `.codex/agents/repodoc-bootstrap.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/doctor.toml` | `.codex/agents/repodoc-doctor.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/consistency-check.toml` | `.codex/agents/repodoc-consistency-check.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/close-openpoint.toml` | `.codex/agents/repodoc-close-openpoint.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/synthesize-specs.toml` | `.codex/agents/repodoc-synthesize-specs.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/expand-specs.toml` | `.codex/agents/repodoc-expand-specs.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/implement-specs.toml` | `.codex/agents/repodoc-implement-specs.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/implement-spec-worker.toml` | `.codex/agents/repodoc-implement-spec-worker.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/scout-spec-worker.toml` | `.codex/agents/repodoc-scout-spec-worker.toml` |
| OpenAI Codex CLI | `src/en/codex/agents/review-spec-worker.toml` | `.codex/agents/repodoc-review-spec-worker.toml` |
| OpenAI Codex CLI | `src/en/skills/spec-expand/SKILL.md` | `.agents/skills/repodoc-spec-expand/SKILL.md` |
| GitHub Copilot | `src/en/copilot/agents/bootstrap.agent.md` | `.github/agents/repodoc-bootstrap.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/doctor.agent.md` | `.github/agents/repodoc-doctor.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/consistency-check.agent.md` | `.github/agents/repodoc-consistency-check.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/close-openpoint.agent.md` | `.github/agents/repodoc-close-openpoint.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/synthesize-specs.agent.md` | `.github/agents/repodoc-synthesize-specs.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/expand-specs.agent.md` | `.github/agents/repodoc-expand-specs.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/implement-specs.agent.md` | `.github/agents/repodoc-implement-specs.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/implement-spec-worker.agent.md` | `.github/agents/repodoc-implement-spec-worker.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/scout-spec-worker.agent.md` | `.github/agents/repodoc-scout-spec-worker.agent.md` |
| GitHub Copilot | `src/en/copilot/agents/review-spec-worker.agent.md` | `.github/agents/repodoc-review-spec-worker.agent.md` |
| GitHub Copilot | `src/en/skills/spec-expand/SKILL.md` | `.agents/skills/repodoc-spec-expand/SKILL.md` (skipped if Codex already wrote it) |

The `repodoc-spec-expand` skill is authored once and copied to whichever native discovery path each selected tool uses: `.claude/skills/` for Claude Code, `.agents/skills/` for Codex and Copilot CLI (which share it). If both Codex and Copilot are selected, the file is written only once.

## Resulting repository layout

```text
<target-repository>/
├── .claude/
│   ├── CLAUDE.md
│   ├── agents/
│   │   ├── repodoc-bootstrap.md
│   │   ├── repodoc-doctor.md
│   │   ├── repodoc-consistency-check.md
│   │   ├── repodoc-close-openpoint.md
│   │   ├── repodoc-synthesize-specs.md
│   │   ├── repodoc-expand-specs.md
│   │   ├── repodoc-expand-spec-worker.md
│   │   ├── repodoc-implement-specs.md
│   │   ├── repodoc-implement-spec-worker.md
│   │   ├── repodoc-scout-spec-worker.md
│   │   └── repodoc-review-spec-worker.md
│   └── skills/
│       └── repodoc-spec-expand/SKILL.md
├── .codex/
│   └── agents/
│       ├── repodoc-bootstrap.toml
│       ├── repodoc-doctor.toml
│       ├── repodoc-consistency-check.toml
│       ├── repodoc-close-openpoint.toml
│       ├── repodoc-synthesize-specs.toml
│       ├── repodoc-expand-specs.toml
│       ├── repodoc-implement-specs.toml
│       ├── repodoc-implement-spec-worker.toml
│       ├── repodoc-scout-spec-worker.toml
│       └── repodoc-review-spec-worker.toml
├── .github/
│   ├── copilot-instructions.md
│   └── agents/
│       ├── repodoc-bootstrap.agent.md
│       ├── repodoc-doctor.agent.md
│       ├── repodoc-consistency-check.agent.md
│       ├── repodoc-close-openpoint.agent.md
│       ├── repodoc-synthesize-specs.agent.md
│       ├── repodoc-expand-specs.agent.md
│       ├── repodoc-implement-specs.agent.md
│       ├── repodoc-implement-spec-worker.agent.md
│       ├── repodoc-scout-spec-worker.agent.md
│       └── repodoc-review-spec-worker.agent.md
├── .agents/
│   └── skills/
│       └── repodoc-spec-expand/SKILL.md
├── repodoc.yaml                       # shared runtime configuration
├── repodoc/
│   ├── memory-protocol.md
│   ├── chatgpt-instruction.md
│   └── claude-chat-instruction.md
└── AGENTS.md
```

## Notes

- The installer does not overwrite instructions already present in `AGENTS.md`, `.claude/CLAUDE.md`, or `.github/copilot-instructions.md`: it adds a block delimited by `<!-- repodoc:start -->` and `<!-- repodoc:end -->`, then updates only that block on later runs.
- Claude Code supports both root `CLAUDE.md` and `.claude/CLAUDE.md`; this project uses `.claude/CLAUDE.md`. Its import is therefore `@../repodoc/memory-protocol.md`.
- Codex reads root `AGENTS.md` and may layer additional files from nested directories.
- Copilot uses `.github/copilot-instructions.md` for repository-wide guidance. Path-specific rules can live under `.github/instructions/*.instructions.md`.
- The generated ChatGPT and Claude Project files are ready-to-paste copies for their respective interfaces; the applications do not read them directly from the repository. They live under `repodoc/` on purpose, so Codex CLI, GitHub Copilot, and Claude Code never risk reading and interpreting them as instructions: those tools only read `AGENTS.md`, `.github/copilot-instructions.md`, and `CLAUDE.md`/`.claude/CLAUDE.md` respectively.

## Upgrade notes for 1.11

Re-run the installer and overwrite RepoDoc-owned protocol and agent files; managed wrapper content is preserved. Existing SPECs remain readable. Migrate them incrementally with `approval`, `publication`, `depends_on`, `implementation`, and `closure`: map `ready` to approved/unpublished and `submitted` to approved/published, never copy `relations.related` into `depends_on`, and do not guess the reason for a legacy `closed` SPEC.

## Upgrade notes for 1.12

Re-run the installer to add the new `repodoc-scout-spec-worker` agent and pick up the updated `repodoc-implement-specs`, `repodoc-implement-spec-worker`, and `repodoc-review-spec-worker`. No SPEC file changes are required: implementation now groups selected SPECs into a batch (`BATCH_ID`), plans it once with a reviewable `repodoc/plans/<BATCH_ID>.md` on `feature/batch-<BATCH_ID>`, and reviews it once on `review/batch-<BATCH_ID>` before per-SPEC integration. Keep SPECs small; split an oversized one into parent/child SPECs by hand before implementing it.

## Upgrade notes for 1.13

Re-run the installer to pick up the new `needs-review` SPEC status and the updated `repodoc-consistency-check`/`repodoc-doctor`. No SPEC migration is required. Direct code changes outside `repodoc-implement-specs` ("vibe coding") remain allowed, but must stay consistent with existing SPECs: a change affecting a `closed` SPEC moves it back to `needs-review` with `implementation.state: partial`, and genuinely new work gets a SPEC created directly at `needs-review` instead of `draft`/`proposed`/`ready`. `repodoc-consistency-check` applies this as an unambiguous fix; `repodoc-doctor` only reports it, read-only. Reviewing a `needs-review` SPEC is a separate, explicit step.

## Upgrade notes for 1.14

Re-run the installer to pick up the updated `repodoc-implement-specs`. It now resolves the batch selection, target, integration mode, and a new `RUN_MODE` up front, before the scout runs, instead of asking mid-run. `RUN_MODE: supervised` (default) keeps the pre-1.14 behavior: the plan pauses for review. `RUN_MODE: unattended`, set only on an explicit instruction (e.g. "run overnight"), skips that pause but never a genuine blocker, and never implies `direct-merge`.

## Upgrade notes for 1.15

Re-run the installer to pick up the updated protocol and `repodoc-implement-specs`. After every SPEC of a batch is integrated, verified, and tagged, an annotated batch tag `batch/<BATCH_ID>/completed` is created on the last integrated SPEC's merge commit and recorded in `implementation.integration.batch_tag` of each SPEC, in the plan, and — when the batch matches a delivery group — under that group in `repodoc/specs/index.md`. Blocked or partial batches get no batch tag. No migration required.

## Upgrade notes for 1.16

Re-run the installer to install root `repodoc.yaml` and update the protocol, agents, and skill. Existing configuration is always preserved, even with overwrite-all. All tools read the same flat YAML mapping; parameter meanings and defaults are documented directly in the YAML comments. Set `exclude_ui_tests: true` for execution without UI tests, set `local_config_path` to an external private YAML for Azure, SQL, and other service data, set `base_branch`, and choose `use_worktree`. Read each parameter’s comments in `repodoc.yaml`; the installed protocol describes the common execution rules.

Keep the populated local configuration outside the repository; `src/shared/local-config.example.yaml` is an empty structure example and is not installed automatically. Existing versioned `repodoc.yaml` files are preserved: migrate any service data out of them before use.

Use `custom_instructions` (a multiline YAML string) for project Git/workflow rules. These override conflicting protocol/agent defaults; null/empty uses those defaults. The installed template creates new SPECs on `base_branch` without PRs, creates each implementation feature from the batch parent, merges it back there after worker checks, then merges/pushes the complete independently reviewed batch into `base_branch`. Only the orchestrator integrates; completion still requires final target/remote verification and tags. It also selects the implementation workflow: the template uses `batch-parent`; without a selection the protocol falls back to `per-spec`. `max_review_cycles` (default 3) sets the review/fix cycles per SPEC. An existing `repodoc.yaml` is preserved, so add new fields such as `custom_instructions` and `max_review_cycles` manually.

## Upgrade notes for 1.17

Not backward compatible with 1.16 and earlier: the templates, the shared configuration, and the component catalog moved under `src/` in the source repository. Installers from 1.16 and earlier download from the old paths and fail, so always run the current `install.py`. Installed files and destinations are unchanged, and an existing `repodoc.yaml` is preserved.
