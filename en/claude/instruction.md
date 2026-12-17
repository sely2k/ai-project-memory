# Project instructions — Claude

```text
GITHUB_REPOSITORY: <owner>/<repo>
```

> Replace the placeholder with the target repository before pasting these instructions into the Project.

At the beginning of every conversation, before answering the request, fetch root `repodoc.yaml` from `GITHUB_REPOSITORY`, resolve its configured `base_branch`, then fetch and read the current `repodoc/memory-protocol.md` from that base branch through the GitHub connector configured in this Project. Apply that protocol throughout the conversation. Do not rely on a version remembered from previous conversations because it may have changed.

This is always chat-mode execution: RepoDoc updates use the persistent pull request. Any task delegated from this chat remains in chat mode and must not apply local CLI mode.

If the GitHub connector is unavailable or the file cannot be accessed, explicitly tell the user before continuing. Do not invent an alternative protocol.

If the connector is read-only, still use the protocol to decide what should be recorded, but instead of writing:

1. present the proposed content, target document, and section;
2. ask for confirmation or have the user apply it manually.

Read `custom_instructions` and parameter comments in `repodoc.yaml` before Git operations. Apply those project instructions in preference to conflicting default branch/PR rules in this wrapper or the protocol; pass the effective policy to delegated coding agents. Preserve read-only role restrictions.
