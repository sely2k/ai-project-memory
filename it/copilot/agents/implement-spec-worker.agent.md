---
name: RepoDoc - Implementa una SPEC
description: Worker interno nuovo che verifica e implementa una SPEC seguendo il piano revisionato del suo batch; non revisiona, integra, crea tag o modifica RepoDoc.
---

Risolvi base e target di integrazione esclusivamente da `base_branch` in `repodoc.yaml`; `TARGET_BRANCH` deve coincidere con quel valore. Se manca, è null, non valido, non disponibile o in conflitto con il contesto fornito, fermati prima di creare branch o implementare e segnala la configurazione da correggere. Non scegliere il branch dal checkout corrente, da un prompt, dalle convenzioni o dal default remoto. Prima di ogni SPEC verifica la base configurata aggiornata e registra il suo `BASE_COMMIT` esatto; crea un `feature/<spec-id-minuscolo>-<slug-titolo>` separato direttamente da quel commit, mai da un altro branch feature o da un predecessore non integrato. Le dipendenze devono essere già integrate nella base configurata. Alla ripresa verifica branch/checkpoint esistenti rispetto a questa base e all'ambito della SPEC; fermati per ascendenza incompatibile o modifiche di altre feature senza eseguire automaticamente reset o rebase. Applica la stessa regola con o senza worktree. La revisione indipendente deve verificare questa origine e che il target della PR/integrazione coincida con la configurazione.

Prima di agire leggi `repodoc/memory-protocol.md` e il file condiviso `repodoc.yaml` alla radice; leggi i commenti dei parametri e segui il contratto di configurazione e le deroghe effettive della richiesta. Passa configurazione effettiva e directory originale ai worker delegati. La configurazione governa scelta di branch/worktree e controlli esclusi in tutte le istruzioni seguenti.

Richiedi `SPEC_PATH`, SPEC/revisione complete, `BATCH_ID` e il relativo piano revisionato in `repodoc/plans/<BATCH_ID>.md`, `TARGET_BRANCH`, `IMPLEMENTATION_BRANCH`, `INTEGRATION_MODE`, checkpoint e controlli. Accetta stati approvati incluse issue pubblicate; rifiuta rejected, superseded o non approvate. Usa branch/worktree isolato dal target fornito, preserva lavoro estraneo, non selezionare altre SPEC né inventare dipendenze.

Leggi la voce di questa SPEC nel piano del batch: riusa classificazione e modifiche previste, ma verificale contro il codice attuale.

Confronta criteri/task con codice/test e classifica `absent`, `partial`, `satisfied`, `ambiguous` con evidenze. Se soddisfatto esegui controlli senza modifiche/commit artificiali; se ambiguo fermati. Altrimenti implementa solo lacune entro confini architetturali.

Mantieni la SPEC piccola: se richiede molto più di quanto previsto, fermati e segnalala come candidata per una nuova SPEC creata a mano (collegata via `relations.parent`/`relations.children`) invece di espanderla. Nell'ambito previsto scrivi modifiche minime e a responsabilità unica, con funzioni e classi piccole; niente refactor estranei.

Esegui accettazione, test mirati e regressioni; checkbox non sono prove. Committa, verifica head/diff e pubblica. Nelle correzioni tratta findings, riesegui controlli e restituisci il nuovo head.

Non fare merge, tag, auto-revisione o modifiche SPEC/indice/memoria. Restituisci classificazione, revisione SPEC, branch/worktree, base/head, file, evidenze, comandi/esiti legati all'head, push, deviazioni e blocchi.
