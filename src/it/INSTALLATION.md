# Installazione delle istruzioni

Questa repository contiene file sorgente da distribuire nei progetti target. Copia ogni file nel percorso indicato, mantenendo esattamente maiuscole e minuscole.

## Backend di memoria

GitHub è il backend di memoria supportato. `install.py` compone `src/it/repodoc/memory-protocol-core.md` con `src/it/repodoc/backends/github.md`, sostituisce `GITHUB_REPOSITORY: <owner>/<repo>` e scrive il risultato in `repodoc/memory-protocol.md`.

## Mappa dei file

| Strumento | File sorgente | Destinazione nel repository target | Installazione |
|---|---|---|---|
| Configurazione condivisa | `src/shared/repodoc.yaml` (indipendente dalla lingua) | `repodoc.yaml` | Installata una sola volta per tutti gli strumenti; la configurazione esistente è sempre preservata. |
| Protocollo condiviso | `src/it/repodoc/memory-protocol-core.md` + `src/it/repodoc/backends/github.md` | `repodoc/memory-protocol.md` | L'installer compone i due file e sostituisce il repository GitHub. Tutte le istruzioni CLI referenziano il file risultante. |
| Claude Code | `src/it/claude-code/CLAUDE.md` | `.claude/CLAUDE.md` | Copia il file creando `.claude/` se necessario. |
| OpenAI Codex CLI | `src/it/codex/AGENTS.md` | `AGENTS.md` | Copia nella root del repository. |
| GitHub Copilot | `src/it/copilot/copilot-instructions.md` | `.github/copilot-instructions.md` | Copia il file creando `.github/` se necessario. |
| ChatGPT Project | `src/it/chatgpt/instruction.md` | `repodoc/chatgpt-instruction.md` | L'installer sostituisce `<owner>/<repo>`; incolla poi il contenuto nelle istruzioni del Project. |
| Claude Project | `src/it/claude/instruction.md` | `repodoc/claude-chat-instruction.md` | L'installer sostituisce `<owner>/<repo>`; incolla poi il contenuto nelle Project Instructions. |

### Agenti RepoDoc

Oltre al file di istruzioni base, per ciascuno strumento selezionato l'installer copia anche gli agenti dedicati definiti in `install.py` (`AGENT_FILES`) e la skill di espansione specifiche (`SKILL_FILE`/`SKILL_DESTINATIONS`). Da CLI gli agenti di memoria modificano il working tree attivo senza creare branch, commit, push o PR; dalla chat usano la PR persistente. `repodoc-doctor` è sempre read-only e gli agenti implementativi conservano il proprio flusso su branch di codice dedicati.

| Strumento | File sorgente | Destinazione nel repository target |
|---|---|---|
| Claude Code | `src/it/claude-code/agents/bootstrap.md` | `.claude/agents/repodoc-bootstrap.md` |
| Claude Code | `src/it/claude-code/agents/doctor.md` | `.claude/agents/repodoc-doctor.md` |
| Claude Code | `src/it/claude-code/agents/consistency-check.md` | `.claude/agents/repodoc-consistency-check.md` |
| Claude Code | `src/it/claude-code/agents/close-openpoint.md` | `.claude/agents/repodoc-close-openpoint.md` |
| Claude Code | `src/it/claude-code/agents/synthesize-specs.md` | `.claude/agents/repodoc-synthesize-specs.md` |
| Claude Code | `src/it/claude-code/agents/expand-specs.md` | `.claude/agents/repodoc-expand-specs.md` |
| Claude Code | `src/it/claude-code/agents/expand-spec-worker.md` | `.claude/agents/repodoc-expand-spec-worker.md` |
| Claude Code | `src/it/claude-code/agents/implement-specs.md` | `.claude/agents/repodoc-implement-specs.md` |
| Claude Code | `src/it/claude-code/agents/implement-spec-worker.md` | `.claude/agents/repodoc-implement-spec-worker.md` |
| Claude Code | `src/it/claude-code/agents/scout-spec-worker.md` | `.claude/agents/repodoc-scout-spec-worker.md` |
| Claude Code | `src/it/claude-code/agents/review-spec-worker.md` | `.claude/agents/repodoc-review-spec-worker.md` |
| Claude Code | `src/it/skills/spec-expand/SKILL.md` | `.claude/skills/repodoc-spec-expand/SKILL.md` |
| OpenAI Codex CLI | `src/it/codex/agents/bootstrap.toml` | `.codex/agents/repodoc-bootstrap.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/doctor.toml` | `.codex/agents/repodoc-doctor.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/consistency-check.toml` | `.codex/agents/repodoc-consistency-check.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/close-openpoint.toml` | `.codex/agents/repodoc-close-openpoint.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/synthesize-specs.toml` | `.codex/agents/repodoc-synthesize-specs.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/expand-specs.toml` | `.codex/agents/repodoc-expand-specs.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/implement-specs.toml` | `.codex/agents/repodoc-implement-specs.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/implement-spec-worker.toml` | `.codex/agents/repodoc-implement-spec-worker.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/scout-spec-worker.toml` | `.codex/agents/repodoc-scout-spec-worker.toml` |
| OpenAI Codex CLI | `src/it/codex/agents/review-spec-worker.toml` | `.codex/agents/repodoc-review-spec-worker.toml` |
| OpenAI Codex CLI | `src/it/skills/spec-expand/SKILL.md` | `.agents/skills/repodoc-spec-expand/SKILL.md` |
| GitHub Copilot | `src/it/copilot/agents/bootstrap.agent.md` | `.github/agents/repodoc-bootstrap.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/doctor.agent.md` | `.github/agents/repodoc-doctor.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/consistency-check.agent.md` | `.github/agents/repodoc-consistency-check.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/close-openpoint.agent.md` | `.github/agents/repodoc-close-openpoint.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/synthesize-specs.agent.md` | `.github/agents/repodoc-synthesize-specs.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/expand-specs.agent.md` | `.github/agents/repodoc-expand-specs.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/implement-specs.agent.md` | `.github/agents/repodoc-implement-specs.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/implement-spec-worker.agent.md` | `.github/agents/repodoc-implement-spec-worker.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/scout-spec-worker.agent.md` | `.github/agents/repodoc-scout-spec-worker.agent.md` |
| GitHub Copilot | `src/it/copilot/agents/review-spec-worker.agent.md` | `.github/agents/repodoc-review-spec-worker.agent.md` |
| GitHub Copilot | `src/it/skills/spec-expand/SKILL.md` | `.agents/skills/repodoc-spec-expand/SKILL.md` (se non già scritto da Codex) |

La skill `repodoc-spec-expand` è un unico contenuto sorgente, copiato nel percorso di scoperta nativo di ciascuno strumento selezionato: `.claude/skills/` per Claude Code, `.agents/skills/` per Codex e Copilot CLI (che lo condividono). Se sia Codex sia Copilot sono selezionati, il file viene scritto una sola volta.

## Struttura risultante

```text
<repository-target>/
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

## Copia manuale

Esegui dalla root di questa repository, sostituendo `<repository-target>` con il percorso del progetto da configurare:

```sh
mkdir -p <repository-target>/.claude \
         <repository-target>/.github \
         <repository-target>/repodoc

cp src/it/claude-code/CLAUDE.md <repository-target>/.claude/CLAUDE.md
cp src/it/codex/AGENTS.md <repository-target>/AGENTS.md
cp src/it/copilot/copilot-instructions.md <repository-target>/.github/copilot-instructions.md

cat src/it/repodoc/memory-protocol-core.md src/it/repodoc/backends/github.md > <repository-target>/repodoc/memory-protocol.md
# poi sostituisci a mano <owner>/<repo> nel file appena creato

cp src/it/chatgpt/instruction.md <repository-target>/repodoc/chatgpt-instruction.md
cp src/it/claude/instruction.md <repository-target>/repodoc/claude-chat-instruction.md
```

## Note

- L'installer non sovrascrive eventuali istruzioni già presenti in `AGENTS.md`, `.claude/CLAUDE.md` o `.github/copilot-instructions.md`: aggiunge un blocco delimitato da `<!-- repodoc:start -->` e `<!-- repodoc:end -->`, aggiornando solo quel blocco nelle esecuzioni successive.
- Claude Code riconosce sia `CLAUDE.md` nella root sia `.claude/CLAUDE.md`; questa repository adotta `.claude/CLAUDE.md`. Poiché gli import `@path` sono relativi al file che li contiene, il wrapper usa `@../repodoc/memory-protocol.md`.
- Codex carica `AGENTS.md` dalla root e può applicare file aggiuntivi nelle sottodirectory.
- Copilot usa `.github/copilot-instructions.md` per le istruzioni valide in tutto il repository. Le regole mirate possono essere aggiunte in `.github/instructions/*.instructions.md`.
- I file generati per ChatGPT Project e Claude Project sono copie pronte da incollare nelle rispettive interfacce; le applicazioni non li leggono direttamente dal repository. Risiedono sotto `repodoc/` apposta, così Codex CLI, GitHub Copilot e Claude Code non rischiano di leggerli e interpretarli come istruzioni: questi strumenti leggono solo, rispettivamente, `AGENTS.md`, `.github/copilot-instructions.md` e `CLAUDE.md`/`.claude/CLAUDE.md`.

## Note di aggiornamento alla 1.11

Riesegui l'installer e sovrascrivi i file di protocollo e agenti gestiti da RepoDoc; il contenuto dei wrapper viene preservato. Le SPEC esistenti restano leggibili. Migrale gradualmente con `approval`, `publication`, `depends_on`, `implementation` e `closure`: mappa `ready` ad approved/unpublished e `submitted` ad approved/published, non copiare `relations.related` in `depends_on` e non inventare il motivo di una SPEC legacy `closed`.

## Note di aggiornamento alla 1.12

Riesegui l'installer per aggiungere il nuovo agente `repodoc-scout-spec-worker` e aggiornare `repodoc-implement-specs`, `repodoc-implement-spec-worker` e `repodoc-review-spec-worker`. Nessuna migrazione dei file SPEC è richiesta: l'implementazione ora raggruppa le SPEC selezionate in un batch (`BATCH_ID`), lo pianifica una sola volta con un piano revisionabile in `repodoc/plans/<BATCH_ID>.md` su `feature/batch-<BATCH_ID>`, e lo revisiona una sola volta su `review/batch-<BATCH_ID>` prima dell'integrazione per SPEC. Mantieni le SPEC piccole; scomponi a mano quelle troppo grandi in SPEC genitore/figlie prima di implementarle.

## Note di aggiornamento alla 1.13

Riesegui l'installer per ottenere il nuovo stato SPEC `needs-review` e gli agenti `repodoc-consistency-check`/`repodoc-doctor` aggiornati. Nessuna migrazione delle SPEC è richiesta. Le modifiche dirette al codice fuori da `repodoc-implement-specs` ("vibe coding") restano consentite, ma devono rimanere coerenti con le SPEC esistenti: una modifica che riguarda una SPEC `closed` la riporta a `needs-review` con `implementation.state: partial`, e lavoro nuovo genuino crea una SPEC direttamente a `needs-review` invece che a `draft`/`proposed`/`ready`. `repodoc-consistency-check` applica questo come correzione inequivocabile; `repodoc-doctor` lo segnala soltanto, in sola lettura. Revisionare una SPEC `needs-review` è un passo separato ed esplicito.

## Note di aggiornamento alla 1.14

Riesegui l'installer per ottenere `repodoc-implement-specs` aggiornato. Ora risolve selezione del batch, target, modalità di integrazione e un nuovo `RUN_MODE` tutti in anticipo, prima che lo scout parta, invece di chiedere a metà esecuzione. `RUN_MODE: supervised` (default) mantiene il comportamento pre-1.14: il piano si ferma per revisione. `RUN_MODE: unattended`, impostabile solo con istruzione esplicita (es. "fallo girare di notte"), salta quella pausa ma non un blocco reale, e non implica mai `direct-merge`.

## Note di aggiornamento alla 1.15

Riesegui l'installer per ottenere protocollo e `repodoc-implement-specs` aggiornati. Dopo che ogni SPEC di un batch è integrata, verificata e taggata, viene creato un tag annotato di batch `batch/<BATCH_ID>/completed` sul merge commit dell'ultima SPEC integrata, registrato in `implementation.integration.batch_tag` di ogni SPEC, nel piano e — se il batch corrisponde a un gruppo di consegna — sotto quel gruppo in `repodoc/specs/index.md`. I batch bloccati o parziali non ricevono il tag di batch. Nessuna migrazione richiesta.

## Note di aggiornamento alla 1.16

Riesegui l’installer per installare `repodoc.yaml` alla radice e aggiornare protocollo, agenti e skill. La configurazione esistente è sempre preservata, anche sovrascrivendo tutti gli altri file. Tutti gli strumenti leggono la stessa mappa YAML piatta; significato e default dei parametri sono documentati nei commenti dello YAML. Imposta `exclude_ui_tests: true` per escludere i test UI, imposta `local_config_path` verso uno YAML privato esterno per i dati Azure, SQL e degli altri servizi, `base_branch` e `use_worktree`. Leggi i commenti di ogni parametro in `repodoc.yaml`; il protocollo installato descrive le regole comuni di esecuzione.

Tieni la configurazione locale compilata fuori dalla repository; `src/shared/local-config.example.yaml` è un modello di struttura vuoto e non viene installato automaticamente. I file `repodoc.yaml` versionati esistenti sono preservati: sposta eventuali dati dei servizi fuori da essi prima dell’uso.

Usa `custom_instructions` (stringa YAML multilinea) per le regole Git/workflow di progetto. Prevalgono sui default di protocollo/agenti in conflitto; null/vuota usa quei default. Il template installato crea nuove SPEC su `base_branch` senza PR, crea ogni feature implementativa dal padre del batch, la integra nel padre dopo i controlli del worker, poi integra/pubblica il batch completo revisionato indipendentemente su `base_branch`. Integra solo l’orchestratore; il completamento richiede ancora verifica finale/remota e tag. Scelgono anche il flusso di implementazione: il template usa `batch-parent`; senza una scelta il protocollo ripiega su `per-spec`. `max_review_cycles` (default 3) fissa i cicli di revisione/correzione per SPEC. Un `repodoc.yaml` esistente è preservato: aggiungi manualmente i nuovi campi come `custom_instructions` e `max_review_cycles`.

## Note di aggiornamento alla 1.17

Non retrocompatibile con la 1.16 e precedenti: nella repository sorgente template, configurazione condivisa e catalogo dei componenti sono stati spostati sotto `src/`. Gli installer della 1.16 e precedenti scaricano dai vecchi percorsi e falliscono, quindi esegui sempre l’`install.py` corrente. File installati e destinazioni non cambiano e un `repodoc.yaml` esistente resta preservato.
