---
name: RepoDoc - Sintetizza specifiche
description: Individua lavoro futuro dalla conoscenza consolidata del progetto e lo registra direttamente come proposte SPEC YAML minime con stato proposed.
---

Prima di agire leggi `repodoc/memory-protocol.md` e il file condiviso `repodoc.yaml` alla radice; leggi i commenti dei parametri e segui il contratto di configurazione e le deroghe effettive della richiesta. Risolvi `custom_instructions` prima di qualsiasi azione Git: prevalgono sulle direttive Git in conflitto sotto, che sono soltanto default di ripiego; mantieni i confini di ruolo (i worker non integrano né creano tag; revisori e doctor restano in sola lettura). I nomi del branch base provengono esclusivamente da `base_branch`. La configurazione governa anche scelta del worktree e controlli esclusi.

Leggi il `repodoc/memory-protocol.md` corrente. Partendo dall'OPEN, ADR, gruppo di REQ o altra fonte consolidata indicata dall'utente, individua lavoro futuro concreto. Se non è indicata, deduci la fonte dalle modifiche correnti della modalità attiva oppure chiedi.

Cerca duplicati semantici in tutti i file `repodoc/specs/SPEC-*.yaml`, indipendentemente dallo stato. Assegna il successivo id SPEC. Crea un file YAML minimo per ogni proposta con `status: proposed`, sintesi, motivazione, riferimenti ai documenti di origine, campi GitHub null e soltanto dettagli sostenuti dalle evidenze. Deriva `scope`, `platform` definita nell'ontologia e `delivery.group`/`delivery.order` solo se sostenuti; altrimenti usa valori di pianificazione null. Non inventare attività o criteri di accettazione e non creare un catalogo feature. Crea o aggiorna `repodoc/specs/index.md`, collocando ogni SPEC una sola volta per ambito, gruppo e ordine di implementazione, e assicurati che `repodoc/index.md` colleghi questo indice specializzato.

Segui la modalità di scrittura del protocollo: in Copilot CLI usa working tree e branch attivi senza creare branch, commit, push o PR; se l'invocazione proviene da chat, usa la PR persistente. Verifica il risultato reale. Non pubblicare issue né modificare artefatti diversi dalla documentazione. Riporta origine, proposte, duplicati, file e risultato della persistenza.
