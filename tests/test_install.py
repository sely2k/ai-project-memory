import tempfile
import tomllib
import unittest
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

import install

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = REPO_ROOT / "src"


class SharedConfigurationTests(unittest.TestCase):
    def test_all_tools_install_one_shared_config_in_both_languages(self):
        for language in ("en", "it"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as directory:
                target = Path(directory)
                with patch.object(install, "choose_language", return_value=language), patch.object(
                    install, "ask_repository", return_value="owner/repo"
                ), patch.object(install, "choose_tools", return_value=list(install.TOOL_FILES)), patch.object(
                    install.Path, "cwd", return_value=target
                ), patch("builtins.print"), patch.object(install, "urlopen") as download:
                    self.assertEqual(install.main(), 0)
                    download.assert_not_called()

                self.assertEqual(
                    (target / "repodoc.yaml").read_bytes(),
                    (TEMPLATE_ROOT / "shared/repodoc.yaml").read_bytes(),
                )
                self.assertEqual(list(target.rglob("repodoc.yaml")), [target / "repodoc.yaml"])
                # Bootstrap installs only the public pointer; private service data stays external.
                self.assertEqual(list(target.rglob("*.yaml")), [target / "repodoc.yaml"])
                public_config = (target / "repodoc.yaml").read_text()
                self.assertIn("local_config_path: null", public_config)
                self.assertIn("custom_instructions: |", public_config)
                self.assertNotIn("azure_client_secret:", public_config)
                self.assertNotIn("sql_connection_string:", public_config)
                protocol = (target / install.PROTOCOL_DESTINATION).read_text()
                self.assertIn("repodoc.yaml", protocol)
                for tool, files in install.AGENT_FILES.items():
                    for _, destination in files:
                        content = (target / destination).read_text()
                        self.assertIn("repodoc.yaml", content)
                        if destination.endswith(".toml"):
                            tomllib.loads(content)
                for destination in set(install.SKILL_DESTINATIONS.values()):
                    self.assertIn("repodoc.yaml", (target / destination).read_text())

                # Even choosing overwrite-all for protocol/agents must keep local settings.
                custom = b"# local settings\nexclude_ui_tests: true\nbase_branch: integration\nuse_worktree: false\ncustom_instructions: |\n  Keep each SPEC on its own branch.\n  Merge to the parent after review.\n"
                (target / "repodoc.yaml").write_bytes(custom)
                with patch.object(install, "choose_language", return_value=language), patch.object(
                    install, "ask_repository", return_value="owner/repo"
                ), patch.object(install, "choose_tools", return_value=list(install.TOOL_FILES)), patch.object(
                    install.Path, "cwd", return_value=target
                ), patch.object(install, "confirm_overwrite", return_value="all"), patch("builtins.print"):
                    self.assertEqual(install.main(), 0)
                self.assertEqual((target / "repodoc.yaml").read_bytes(), custom)

    def test_existing_config_needs_no_template_download_or_confirmation(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            (target / "repodoc.yaml").write_text("# preserve even an empty configuration\n")
            with patch.object(install, "read_template") as read, patch.object(
                install, "confirm_overwrite"
            ) as confirm, patch("builtins.print"):
                self.assertFalse(install.install_config(target))
                read.assert_not_called()
                confirm.assert_not_called()

    def test_git_policy_and_parent_are_resolved_from_shared_config(self):
        for language in ("en", "it"):
            sources = [install.PROTOCOL_CORE, install.GITHUB_BACKEND]
            sources.extend(
                source for files in install.AGENT_FILES.values() for source, _ in files
                if "implement-spec" in source or "review-spec-worker" in source
            )
            for source in sources:
                with self.subTest(language=language, source=source):
                    content = (TEMPLATE_ROOT / language / source).read_text()
                    for required in ("base_branch", "repodoc.yaml", "custom_instructions", "PARENT_BRANCH", "BASE_COMMIT", "TARGET_BRANCH"):
                        self.assertIn(required, content)
                    self.assertIn("exclusively" if language == "en" else "esclusivamente", content)
                    self.assertNotRegex(content, r"`(?:develop|main|master)`")
            protocol = install.compose_protocol(language)
            self.assertNotIn("project convention, remote default", protocol)
            self.assertNotIn("convenzione di progetto, default remoto", protocol)

    def test_shared_config_preserves_batch_and_unattended_contracts(self):
        for language in ("en", "it"):
            protocol = install.compose_protocol(language)
            self.assertIn(f"repodoc:version {install.REPODOC_VERSION}", protocol)
            for required in ("needs-review", "RUN_MODE", "unattended", "BATCH_ID", "batch_tag"):
                self.assertIn(required, protocol)
            for files in install.AGENT_FILES.values():
                for source, _ in files:
                    if "scout-spec-worker" in source or "implement-specs." in source:
                        content = (TEMPLATE_ROOT / language / source).read_text()
                        for required in ("base_branch", "repodoc.yaml", "BATCH_ID", "depends_on"):
                            self.assertIn(required, content)
                        self.assertIn("custom_instructions", content)

    def test_all_entry_points_honor_custom_instructions_and_read_only_roles(self):
        for language in ("en", "it"):
            sources = [source for source, _ in install.TOOL_FILES.values()]
            sources += [source for files in install.AGENT_FILES.values() for source, _ in files]
            sources.append(install.SKILL_FILE)
            for source in sources:
                with self.subTest(language=language, source=source):
                    content = (TEMPLATE_ROOT / language / source).read_text()
                    self.assertIn("custom_instructions", content)
                    if "review-spec-worker" in source:
                        for required in ("PARENT_BRANCH", "BASE_COMMIT", "BATCH_HEAD_COMMIT", "blocking_findings"):
                            self.assertIn(required, content)
            protocol = install.compose_protocol(language)
            self.assertIn("fallback" if language == "en" else "ripiego", protocol)
            self.assertIn("do not merge or tag" if language == "en" else "non integrano né creano tag", protocol)

    def test_protocol_defines_two_named_workflows_used_by_every_orchestrator(self):
        for language in ("en", "it"):
            protocol = install.compose_protocol(language)
            self.assertIn("#### `per-spec`", protocol)
            self.assertIn("#### `batch-parent`", protocol)
            self.assertIn("max_review_cycles", protocol)
            # One version marker, stamped by the installer rather than written in the sources.
            self.assertEqual(protocol.count("repodoc:version"), 1)
            self.assertNotIn("repodoc:version", (TEMPLATE_ROOT / language / install.PROTOCOL_CORE).read_text())
            for files in install.AGENT_FILES.values():
                for source, _ in files:
                    content = (TEMPLATE_ROOT / language / source).read_text()
                    if "implement-specs." in source:
                        for required in ("WORKFLOW", "per-spec", "batch-parent", "max_review_cycles", "BATCH_HEAD_COMMIT"):
                            self.assertIn(required, content, f"missing {required} in {language}/{source}")
                    if "-worker" in source or "spec-expand" in source:
                        # Leaf agents delegate to nobody.
                        self.assertNotIn("delegated workers", content)
                        self.assertNotIn("worker delegati", content)

    def test_shared_config_template_is_language_neutral_and_selects_a_workflow(self):
        config = (TEMPLATE_ROOT / "shared/repodoc.yaml").read_text(encoding="utf-8")
        self.assertIn("max_review_cycles: 3", config)
        instructions = config.split("custom_instructions: |", 1)[1]
        self.assertIn("batch-parent", instructions)
        self.assertIn("direct-merge", instructions)
        self.assertTrue(instructions.isascii(), "custom_instructions template must be plain English")

    def test_installation_docs_list_every_catalog_destination(self):
        destinations = {destination for files in install.AGENT_FILES.values() for _, destination in files}
        for language in ("en", "it"):
            installation = (TEMPLATE_ROOT / language / "INSTALLATION.md").read_text(encoding="utf-8")
            for destination in destinations:
                self.assertIn(destination, installation, f"{language}/INSTALLATION.md misses {destination}")
                self.assertIn(Path(destination).name, installation.split("```text", 1)[1])


class ManagedInstructionTests(unittest.TestCase):
    def test_remote_templates_use_github_with_cdn_fallback(self):
        urls = install.template_base_urls()

        self.assertEqual(urls[0], "https://raw.githubusercontent.com/sely2k/ai-project-memory/main/src")
        self.assertEqual(urls[1], "https://cdn.jsdelivr.net/gh/sely2k/ai-project-memory@main/src")

    def test_standalone_installer_downloads_shared_catalog(self):
        catalog = (TEMPLATE_ROOT / "shared/catalog.json").read_bytes()
        with tempfile.TemporaryDirectory() as directory, patch.object(
            install, "__file__", str(Path(directory) / "install.py")
        ), patch.object(install, "urlopen", return_value=BytesIO(catalog)) as download:
            self.assertEqual(install.load_catalog(), install.CATALOG)
        self.assertEqual(download.call_args.args[0], f"{install.template_base_urls()[0]}/shared/catalog.json")

    def test_remote_template_falls_back_to_cdn_after_github_timeout(self):
        with patch.object(install.Path, "is_file", return_value=False), patch.object(
            install, "urlopen", side_effect=[TimeoutError("timed out"), BytesIO(b"template")]
        ) as mocked_urlopen:
            content = install.read_template("en", install.PROTOCOL_CORE)

        self.assertEqual(content, "template")
        self.assertEqual(mocked_urlopen.call_count, 2)
        self.assertIn("raw.githubusercontent.com", mocked_urlopen.call_args_list[0].args[0])
        self.assertIn("cdn.jsdelivr.net", mocked_urlopen.call_args_list[1].args[0])

    def test_adds_block_without_replacing_existing_content(self):
        existing = "# Existing instructions\n\nKeep this rule.\n"
        content = "<!--\nTemplate comments.\n-->\n\n# RepoDoc\n\nRead the protocol.\n"
        merged, action = install.merge_managed_content(existing, content)

        self.assertTrue(merged.startswith(existing))
        self.assertIn("Keep this rule.", merged)
        self.assertEqual(merged.count(install.MANAGED_BLOCK_START), 1)
        self.assertIn(f"{install.MANAGED_BLOCK_START}\n{install.MANAGED_BLOCK_VERSION}\n# RepoDoc", merged)
        self.assertNotIn("Template comments.", merged)
        self.assertEqual(action, "Added RepoDoc instructions to")

    def test_updates_only_the_managed_block(self):
        original, _ = install.merge_managed_content("User content\n", "Old RepoDoc content")
        updated, action = install.merge_managed_content(original, "New RepoDoc content")

        self.assertIn("User content", updated)
        self.assertNotIn("Old RepoDoc content", updated)
        self.assertIn("New RepoDoc content", updated)
        self.assertEqual(updated.count(install.MANAGED_BLOCK_START), 1)
        self.assertEqual(updated.count(install.MANAGED_BLOCK_VERSION), 1)
        self.assertEqual(action, "Updated")

    def test_rejects_malformed_markers(self):
        with self.assertRaises(RuntimeError):
            install.merge_managed_content("<!-- repodoc:start -->\nbroken", "content")

    def test_installer_preserves_an_existing_agents_file(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            agents = target / "AGENTS.md"
            agents.write_text("# Team rules\n\nNever remove this.\n", encoding="utf-8")

            install.install_managed_file("codex/AGENTS.md", "AGENTS.md", "en", {"GITHUB_REPOSITORY": "owner/repo"}, target)

            result = agents.read_text(encoding="utf-8")
            self.assertIn("Never remove this.", result)
            self.assertIn("repodoc/memory-protocol.md", result)
            self.assertEqual(result.count(install.MANAGED_BLOCK_START), 1)


class InjectVersionTests(unittest.TestCase):
    def test_keeps_yaml_front_matter_at_the_very_start(self):
        content = "---\nname: repodoc-example\ndescription: x\n---\nBody text.\n"
        result = install.inject_version(content, ".claude/agents/repodoc-example.md")

        self.assertTrue(result.startswith("---\n"))
        self.assertIn(f"<!-- repodoc:version {install.REPODOC_VERSION} -->", result)
        self.assertIn("Body text.", result)

    def test_uses_a_toml_comment_for_toml_destinations(self):
        content = 'name = "repodoc-example"\n'
        result = install.inject_version(content, ".codex/agents/repodoc-example.toml")

        self.assertTrue(result.startswith(f"# repodoc:version {install.REPODOC_VERSION}"))
        tomllib.loads(result)

    def test_prepends_html_comment_for_plain_markdown(self):
        content = "# Title\n\nBody.\n"
        result = install.inject_version(content, "repodoc/claude-chat-instruction.md")

        self.assertTrue(result.startswith(f"<!-- repodoc:version {install.REPODOC_VERSION} -->"))


class AgentTemplateTests(unittest.TestCase):
    def test_github_is_the_only_supported_backend(self):
        for language in ("it", "en"):
            protocol = install.compose_protocol(language)
            self.assertIn("Backend: GitHub", protocol)
            self.assertNotIn("Backend: Notion", protocol)
            self.assertNotIn("Backend: Google Docs", protocol)

        self.assertEqual(install.GITHUB_BACKEND, "repodoc/backends/github.md")
        self.assertFalse((TEMPLATE_ROOT / "it/repodoc/backends/notion.md").exists())
        self.assertFalse((TEMPLATE_ROOT / "it/repodoc/backends/google-docs.md").exists())
        self.assertFalse((TEMPLATE_ROOT / "en/repodoc/backends/notion.md").exists())
        self.assertFalse((TEMPLATE_ROOT / "en/repodoc/backends/google-docs.md").exists())

    def test_every_agent_and_skill_source_exists_for_both_languages(self):
        for language in ("it", "en"):
            for files in install.AGENT_FILES.values():
                for source, _ in files:
                    path = TEMPLATE_ROOT / language / source
                    self.assertTrue(path.is_file(), f"missing template: {path}")
            skill_path = TEMPLATE_ROOT / language / install.SKILL_FILE
            self.assertTrue(skill_path.is_file(), f"missing skill template: {skill_path}")

    def test_codex_agent_templates_are_valid_toml_once_versioned(self):
        for language in ("it", "en"):
            for source, destination in install.AGENT_FILES["codex"]:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                versioned = install.inject_version(content, destination)
                parsed = tomllib.loads(versioned)
                self.assertIn("name", parsed)
                self.assertIn("description", parsed)

    def test_claude_and_copilot_agent_templates_start_with_front_matter(self):
        for language in ("it", "en"):
            for tool in ("claude-code", "copilot"):
                for source, _ in install.AGENT_FILES[tool]:
                    content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                    self.assertTrue(content.startswith("---\n"), f"{language}/{source} is missing front matter")

    def test_skill_template_starts_with_front_matter(self):
        for language in ("it", "en"):
            content = (TEMPLATE_ROOT / language / install.SKILL_FILE).read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\n"))

    def test_spec_workflow_has_no_intermediate_feature_catalog(self):
        for language in ("it", "en"):
            sources = {
                install.SKILL_FILE,
                "repodoc/memory-protocol-core.md",
                "repodoc/backends/github.md",
            }
            for files in install.AGENT_FILES.values():
                sources.update(source for source, _ in files)

            for source in sources:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                self.assertNotIn("features.md", content, f"legacy catalog reference in {language}/{source}")
                self.assertNotIn("specs-catalog", content, f"legacy catalog type in {language}/{source}")

    def test_protocol_defines_proposed_spec_lifecycle(self):
        expected_statuses = ("draft", "proposed", "ready", "submitted", "closed", "rejected", "superseded")
        for language in ("it", "en"):
            content = (TEMPLATE_ROOT / language / install.PROTOCOL_CORE).read_text(encoding="utf-8")
            for status in expected_statuses:
                self.assertIn(status, content)
            self.assertIn("summary:", content)
            self.assertIn("motivation:", content)
            self.assertIn("sources:", content)
            self.assertIn("body: null", content)

    def test_spec_index_is_defined_and_maintained_by_spec_agents(self):
        agent_sources = (
            "claude-code/agents/consistency-check.md",
            "claude-code/agents/synthesize-specs.md",
            "claude-code/agents/expand-specs.md",
            "claude-code/agents/expand-spec-worker.md",
            "codex/agents/consistency-check.toml",
            "codex/agents/synthesize-specs.toml",
            "codex/agents/expand-specs.toml",
            "copilot/agents/consistency-check.agent.md",
            "copilot/agents/synthesize-specs.agent.md",
            "copilot/agents/expand-specs.agent.md",
            install.SKILL_FILE,
        )
        for language in ("it", "en"):
            protocol = (TEMPLATE_ROOT / language / install.PROTOCOL_CORE).read_text(encoding="utf-8")
            github = (TEMPLATE_ROOT / language / "repodoc/backends/github.md").read_text(encoding="utf-8")
            self.assertIn("specs-index", protocol)
            self.assertIn("repodoc/specs/index.md", github)

            for source in agent_sources:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                self.assertIn("repodoc/specs/index.md", content, f"missing specs index handling in {language}/{source}")

    def test_protocol_defines_scoped_ordered_delivery_and_platform_ontology(self):
        expectations = {
            "en": ("scope:", "platform:", "delivery:", "implementation group", "repodoc/ontology.md", "<base-name>-<suffix>"),
            "it": ("scope:", "platform:", "delivery:", "gruppo di implementazione", "repodoc/ontology.md", "<nome-base>-<suffisso>"),
        }
        for language, required in expectations.items():
            protocol = (TEMPLATE_ROOT / language / install.PROTOCOL_CORE).read_text(encoding="utf-8")
            github = (TEMPLATE_ROOT / language / "repodoc/backends/github.md").read_text(encoding="utf-8")
            combined = protocol + github
            for value in required:
                self.assertIn(value, combined)

            for source in (
                "claude-code/agents/implement-specs.md",
                "codex/agents/implement-specs.toml",
                "copilot/agents/implement-specs.agent.md",
            ):
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                self.assertIn("delivery.order", content)
                self.assertIn("ontology" if language == "en" else "ontologia", content.lower())

    def test_implementation_agents_use_one_fresh_worker_per_ready_spec(self):
        pairs = {
            "claude-code": ("claude-code/agents/implement-specs.md", "claude-code/agents/implement-spec-worker.md", "claude-code/agents/review-spec-worker.md"),
            "codex": ("codex/agents/implement-specs.toml", "codex/agents/implement-spec-worker.toml", "codex/agents/review-spec-worker.toml"),
            "copilot": ("copilot/agents/implement-specs.agent.md", "copilot/agents/implement-spec-worker.agent.md", "copilot/agents/review-spec-worker.agent.md"),
        }
        for language in ("it", "en"):
            for tool, (orchestrator_source, worker_source, reviewer_source) in pairs.items():
                mapped_sources = {source for source, _ in install.AGENT_FILES[tool]}
                self.assertIn(orchestrator_source, mapped_sources)
                self.assertIn(worker_source, mapped_sources)
                self.assertIn(reviewer_source, mapped_sources)

                orchestrator = (TEMPLATE_ROOT / language / orchestrator_source).read_text(encoding="utf-8")
                worker = (TEMPLATE_ROOT / language / worker_source).read_text(encoding="utf-8")
                reviewer = (TEMPLATE_ROOT / language / reviewer_source).read_text(encoding="utf-8")
                for required in ("repodoc-implement-spec-worker", "repodoc-review-spec-worker", "pull-request", "direct-merge"):
                    self.assertIn(required, orchestrator)
                for required in ("SPEC_PATH", "TARGET_BRANCH", "IMPLEMENTATION_BRANCH", "INTEGRATION_MODE"):
                    self.assertIn(required, worker)
                for required in ("BASE_COMMIT", "HEAD_COMMIT", "blocking_findings", "observations", "verified_references"):
                    self.assertIn(required, reviewer)

    def test_implementation_train_contract_is_resumable_reviewed_and_tagged(self):
        orchestrators = (
            "claude-code/agents/implement-specs.md",
            "codex/agents/implement-specs.toml",
            "copilot/agents/implement-specs.agent.md",
        )
        for language in ("it", "en"):
            for source in orchestrators:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                for required in (
                    "depends_on", "relations.related", "absent", "partial", "satisfied", "ambiguous",
                    "MAX_REVIEW_CYCLES", "implementation", "verified", "completed", "base_branch",
                ):
                    self.assertIn(required, content, f"missing {required} in {language}/{source}")
                self.assertIn("annotated" if language == "en" else "annotato", content)
                self.assertIn("spec/<", content)

    def test_protocol_separates_spec_lifecycle_and_defines_checkpoint_schema(self):
        required = (
            "approval:", "publication:", "depends_on:", "implementation:", "state: not_started",
            "checkpoint_commit:", "spec_revision:", "checks:", "review:", "blocker:",
            "merge_commit:", "tag:", "closure:", "reason:", "relations.related",
        )
        for language in ("it", "en"):
            protocol = (TEMPLATE_ROOT / language / install.PROTOCOL_CORE).read_text(encoding="utf-8")
            for value in required:
                self.assertIn(value, protocol, f"missing {value} in {language} protocol")
            self.assertIn("submitted", protocol)
            self.assertIn("spec/<", protocol)

    def test_reviewers_are_read_only_and_commit_specific(self):
        reviewers = {
            "claude-code": "claude-code/agents/review-spec-worker.md",
            "codex": "codex/agents/review-spec-worker.toml",
            "copilot": "copilot/agents/review-spec-worker.agent.md",
        }
        for language in ("it", "en"):
            for tool, source in reviewers.items():
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8")
                self.assertIn("HEAD_COMMIT", content)
                self.assertIn("pass", content)
                self.assertNotIn("Edit, Write", content)
                if tool == "claude-code":
                    front_matter = content.split("---", 2)[1]
                    self.assertNotIn("Edit", front_matter)
                    self.assertNotIn("Write", front_matter)

    def test_documentation_contains_migration_and_ready_to_use_train_example(self):
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Upgrading existing installations to 1.11", readme)
        self.assertIn("SPEC-001 through SPEC-005", readme)
        self.assertIn("Use the base branch configured in repodoc.yaml.", readme)
        for language, heading in (("en", "Upgrade notes for 1.11"), ("it", "Note di aggiornamento alla 1.11")):
            installation = (TEMPLATE_ROOT / language / "INSTALLATION.md").read_text(encoding="utf-8")
            self.assertIn(heading, installation)
            self.assertIn("repodoc-review-spec-worker", installation)

    def test_protocol_requires_isolated_spec_implementation_workers(self):
        for language in ("it", "en"):
            protocol = (TEMPLATE_ROOT / language / install.PROTOCOL_CORE).read_text(encoding="utf-8")
            self.assertIn("direct-merge", protocol)
            self.assertIn("pull request", protocol.lower())
            self.assertIn("worker", protocol.lower())

    def test_bootstrap_agents_gather_context_one_question_at_a_time(self):
        sources = (
            "claude-code/agents/bootstrap.md",
            "codex/agents/bootstrap.toml",
            "copilot/agents/bootstrap.agent.md",
        )
        for language in ("it", "en"):
            for source in sources:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8").lower()
                self.assertIn("repodoc/project.md", content)
                self.assertIn("repodoc/index.md", content)
                self.assertIn("one question at a time" if language == "en" else "una sola domanda alla volta", content)

    def test_cli_memory_agents_keep_fallbacks_but_resolve_custom_instructions_first(self):
        sources = (
            "claude-code/agents/bootstrap.md",
            "claude-code/agents/consistency-check.md",
            "claude-code/agents/close-openpoint.md",
            "claude-code/agents/synthesize-specs.md",
            "claude-code/agents/expand-specs.md",
            "claude-code/agents/expand-spec-worker.md",
            "codex/agents/bootstrap.toml",
            "codex/agents/consistency-check.toml",
            "codex/agents/close-openpoint.toml",
            "codex/agents/synthesize-specs.toml",
            "codex/agents/expand-specs.toml",
            install.SKILL_FILE,
        )
        for language in ("it", "en"):
            prohibition = "non creare o cambiare branch" if language == "it" else "do not create or switch branches"
            for source in sources:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8").lower()
                self.assertIn("working tree", content, f"missing local working-tree policy in {language}/{source}")
                self.assertIn(prohibition, content, f"missing fallback branch prohibition in {language}/{source}")
                self.assertIn("custom_instructions", content)

    def test_github_protocol_distinguishes_cli_from_chat(self):
        for language in ("it", "en"):
            github = (TEMPLATE_ROOT / language / install.GITHUB_BACKEND).read_text(encoding="utf-8").lower()
            self.assertIn("local cli" if language == "en" else "cli locale", github)
            self.assertIn("remote chat" if language == "en" else "chat remota", github)
            self.assertIn("do not create or switch branches" if language == "en" else "non creare o cambiare branch", github)
            self.assertIn("persistent" if language == "en" else "persistente", github)

            for source in ("chatgpt/instruction.md", "claude/instruction.md"):
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8").lower()
                self.assertIn("chat mode" if language == "en" else "modalità chat", content)
                self.assertIn("persistent" if language == "en" else "persistente", content)

            for source in (
                "copilot/agents/bootstrap.agent.md",
                "copilot/agents/consistency-check.agent.md",
                "copilot/agents/close-openpoint.agent.md",
                "copilot/agents/synthesize-specs.agent.md",
                "copilot/agents/expand-specs.agent.md",
            ):
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8").lower()
                self.assertIn("copilot cli", content)
                self.assertIn("chat", content)

    def test_doctor_agents_are_read_only_and_do_not_check_updates(self):
        sources = (
            "claude-code/agents/doctor.md",
            "codex/agents/doctor.toml",
            "copilot/agents/doctor.agent.md",
        )
        for language in ("it", "en"):
            for source in sources:
                content = (TEMPLATE_ROOT / language / source).read_text(encoding="utf-8").lower()
                self.assertIn("read-only", content)
                self.assertIn("pass", content)
                self.assertIn("warn", content)
                self.assertIn("error", content)
                self.assertIn("skip", content)
                self.assertIn("do not check" if language == "en" else "non verificare", content)

            claude_doctor = (TEMPLATE_ROOT / language / sources[0]).read_text(encoding="utf-8")
            front_matter = claude_doctor.split("---", 2)[1]
            self.assertNotIn("Edit", front_matter)
            self.assertNotIn("Write", front_matter)

