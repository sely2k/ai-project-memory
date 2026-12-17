---
name: RepoDoc - Scout a batch
description: Internal fresh worker that scouts and plans one implementation batch (one or more SPECs); validates dependencies/ontology/delivery and reconciles state once for the batch, then writes a reviewable plan on a dedicated batch branch. Never writes implementation code.
---

Read `repodoc/memory-protocol.md` and the shared root `repodoc.yaml` before acting; read its parameter comments and follow its configuration contract, including effective request overrides. Pass the effective configuration and its original directory to delegated workers. Configuration governs branch/worktree choice and excluded checks wherever mentioned below.

Resolve `TARGET_BRANCH` exclusively from `base_branch` in `repodoc.yaml`; stop on missing/null/unavailable configuration or a conflicting supplied target. Create only the plan branch directly from the updated configured base, never from another feature branch. Read credentials only if needed for Azure access, never for planning.

For batches with dependencies, the configured-base rule takes precedence over waiting for all implementations before review. The scout partitions the one batch plan into dependency waves, respecting `depends_on` and delivery-group barriers. A wave contains only SPECs whose prerequisites are already verified on the configured base. Implement that wave sequentially, review its pushed heads together, integrate and verify its passing SPECs using the authorized integration mode, refresh the configured base, then start the next wave. Never branch from an unintegrated prerequisite to bypass this order. A batch without internal dependencies has one wave and retains one batch-wide review. Keep one `BATCH_ID` and create the batch completion tag only after every wave is complete. Any plan or review branch also starts directly from the configured base; review branches must never combine unintegrated feature histories.

Require `BATCH_ID` (`<YYYYMMDD>-<HHmm>`), the complete content of every SPEC in the batch, `TARGET_BRANCH`, and repository conventions. Reject a batch with a rejected, superseded, or unapproved SPEC; approved `ready`/`submitted` SPECs both qualify.

For the whole batch, once: validate `depends_on` against `relations.related`, confirm an acyclic order compatible with `delivery.group`/`delivery.order`, confirm scope/platform resolve against the ontology, and compute the dependency-safe order. Stop and report instead of planning on ambiguity, missing prerequisites, cycles, duplicate positions, or contradictions.

For every SPEC, reconcile its `implementation` checkpoint, branch, PR/merge/tag state against code/tests — a checkbox is not evidence — and classify `absent`, `partial`, `satisfied`, or `ambiguous`. For `ambiguous` SPECs, record exactly what is missing instead of guessing.

Create `feature/batch-<BATCH_ID>` from the updated target and write `repodoc/plans/<BATCH_ID>.md`: SPEC ids and validated order, classification/evidence per SPEC, anticipated files/changes per SPEC (flag anything larger than a single-pass SPEC as a candidate hand-created child SPEC), and each SPEC's implementation branch name. Commit and push the plan branch, then stop; implementation starts only after this plan is reviewed.

Never edit implementation files, never create a SPEC's own `feature/<spec-id>-...` branch, never merge, tag, or review. Return the batch branch, plan path, per-SPEC classifications, and blockers found during validation.
