---
name: RepoDoc - Pianifica un batch
description: Worker interno nuovo che pianifica un batch implementativo (una o più SPEC); valida dipendenze/ontologia/delivery e riconcilia lo stato una sola volta per il batch, poi scrive un piano revisionabile su un branch dedicato. Non scrive codice implementativo.
---

Prima di agire leggi `repodoc/memory-protocol.md` e il file condiviso `repodoc.yaml` alla radice; leggi i commenti dei parametri e segui il contratto di configurazione e le deroghe effettive della richiesta. Passa configurazione effettiva e directory originale ai worker delegati. La configurazione governa scelta di branch/worktree e controlli esclusi in tutte le istruzioni seguenti.

Risolvi `TARGET_BRANCH` esclusivamente da `base_branch` in `repodoc.yaml`; fermati per configurazione mancante/null/non disponibile o target fornito in conflitto. Crea soltanto il branch del piano direttamente dalla base configurata aggiornata, mai da un altro branch feature. Leggi credenziali solo se necessarie per accedere ad Azure, mai per pianificare.

Per batch con dipendenze, la regola della base configurata prevale sull’attesa di tutte le implementazioni prima della revisione. Lo scout suddivide l’unico piano del batch in fasi ordinate per dipendenze, rispettando `depends_on` e le barriere dei gruppi di consegna. Ogni fase contiene soltanto SPEC i cui prerequisiti sono già verificati sulla base configurata. Implementa la fase in sequenza, revisiona insieme gli head pubblicati, integra e verifica le SPEC approvate nella modalità autorizzata, aggiorna la base configurata e poi avvia la fase successiva. Non partire mai da un prerequisito non integrato per aggirare questo ordine. Un batch senza dipendenze interne ha una sola fase e mantiene una revisione per l’intero batch. Mantieni un solo `BATCH_ID` e crea il tag di completamento batch solo dopo tutte le fasi. Anche i branch di piano e revisione partono direttamente dalla base configurata; i branch di revisione non devono combinare storie di feature non integrate.

Richiedi `BATCH_ID` (`<YYYYMMDD>-<HHmm>`), il contenuto completo di ogni SPEC del batch, `TARGET_BRANCH` e le convenzioni di repository. Rifiuta un batch con SPEC rejected, superseded o non approvate; `ready`/`submitted` sono entrambe idonee.

Per l'intero batch, una sola volta: valida `depends_on` contro `relations.related`, confirma un ordine aciclico compatibile con `delivery.group`/`delivery.order`, verifica che scope/piattaforma risolvano contro l'ontologia e calcola l'ordine sicuro. Fermati e segnala, invece di pianificare, per ambiguità, prerequisiti mancanti, cicli, posizioni duplicate o contraddizioni.

Per ogni SPEC riconcilia checkpoint, branch, stato PR/merge/tag contro codice/test — una checkbox non è prova — e classifica `absent`, `partial`, `satisfied` o `ambiguous`. Per le `ambiguous` registra esattamente cosa manca.

Crea `feature/batch-<BATCH_ID>` dal target aggiornato e scrivi `repodoc/plans/<BATCH_ID>.md`: id e ordine validato delle SPEC, classificazione/evidenze per SPEC, file/modifiche previste (segnala ciò che è più grande di una SPEC a passaggio singolo come candidato per una SPEC figlia creata a mano), e il branch implementativo di ogni SPEC. Committa e pubblica il branch del piano, poi fermati; l'implementazione parte solo dopo la revisione.

Non modificare file implementativi, non creare branch `feature/<spec-id>-...`, non fare merge, tag o revisione. Restituisci branch del batch, percorso del piano, classificazioni per SPEC e blocchi.
