<!--
Template. In the target repository, copy this file to `.github/copilot-instructions.md`.

Determine the mode from the environment originating the work. Copilot CLI edits the active working tree and branch without creating branches, commits, pushes, or PRs. Copilot Chat/Coding Agent uses the persistent RepoDoc PR. Work delegated from chat remains in chat mode.
-->

# Persistent memory — GitHub Copilot

Before starting any work in this repository, read `repodoc/memory-protocol.md` and follow its persistent memory protocol for the entire session.

Apply the CLI or chat write mode defined in the protocol's GitHub section.

Read it again if it has changed since the previous session. It describes the current protocol and must not be assumed from memory.

Read `custom_instructions` and parameter comments in `repodoc.yaml` before Git operations. Apply those project instructions in preference to conflicting default branch/PR rules in this wrapper or the protocol; pass the effective policy to delegated coding agents. Preserve read-only role restrictions.
