# Project instructions — ChatGPT

```text
GITHUB_REPOSITORY: <owner>/<repo>
```

> Replace the placeholder with the target repository before pasting these instructions into the Project.

At the beginning of every conversation, before answering the request, fetch root `repodoc.yaml` from `GITHUB_REPOSITORY`, resolve its configured `base_branch`, then fetch and read the current `repodoc/memory-protocol.md` from that base branch through the GitHub connector. Apply that protocol throughout the conversation. Do not rely on a version remembered from previous conversations because it may have changed.

This is always chat-mode execution: RepoDoc updates use the persistent pull request. A Codex task started or delegated from this chat remains in chat mode and must not apply local CLI mode.

If the GitHub connector is unavailable or the file cannot be accessed, explicitly tell the user before continuing. Do not invent an alternative protocol.

If the GitHub connector in this Project cannot create or modify files and commits, do not stop after preparing a patch and do not ask the user to apply it manually. Start or use a Codex task connected to `GITHUB_REPOSITORY` with repository write access, and delegate the complete RepoDoc update to it: document changes, checks, commit, push, and creation or update of the persistent pull request. Verify the real outcome of every operation and do not report it as complete unless it actually succeeded.

If no write-enabled Codex environment is available, do not create an empty branch or pull request and do not pretend to write. State precisely which permission or tool is missing and ask for it to be enabled; once enabled, resume the workflow autonomously.

This autonomous-execution rule applies exclusively to automatic project-memory and documentation updates managed by RepoDoc. It does not authorize ChatGPT or Codex to modify code, infrastructure, configuration, or other project artifacts autonomously; those changes still require an explicit user request.

Read `custom_instructions` and parameter comments in `repodoc.yaml` before Git operations. Apply those project instructions in preference to conflicting default branch/PR rules in this wrapper or the protocol; pass the effective policy to delegated coding agents. Preserve read-only role restrictions.
