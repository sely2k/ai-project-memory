# Protocollo di memoria persistente

Fonte unica di verità del protocollo. Non duplicare questo contenuto altrove: gli altri file del pacchetto linguistico devono limitarsi a referenziarlo.

Questo progetto usa un backend esterno come **memoria persistente e fonte di verità** delle informazioni consolidate. Le regole operative del backend configurato (dove si scrive, come si organizza, come si revisiona) sono descritte in [Backend di memoria](#backend-di-memoria).

La chat è memoria temporanea; il backend configurato è memoria persistente, strutturata e versionata.

## Configurazione operativa condivisa

Prima di qualsiasi operazione RepoDoc, leggi `repodoc.yaml` alla radice del repository, anche negli agenti e nelle skill invocati direttamente. È la configurazione unica per tutti gli strumenti, le lingue, gli orchestratori, gli implementatori e i revisori; non crearne copie specifiche per strumento. Rileggila se cambia e passa impostazioni effettive e directory originale della configurazione ai worker delegati, anche nei worktree. Sono istruzioni interpretate dal coding agent, non un runtime eseguibile o uno script di login Azure.

`repodoc.yaml` è una mappa YAML piatta e versionata con opzioni dell’agente e il riferimento a un file di configurazione locale privato. I commenti sono il riferimento canonico per scopo, tipo, default e comportamento: leggili e conservali. Dati dei servizi e secret risiedono soltanto nel file esterno, mai nello YAML versionato o nella memoria del progetto. Aggiungi nuovi parametri dei servizi con commenti esplicativi nel file esterno; non duplicare un catalogo nel protocollo. Passa ai worker soltanto impostazioni pubbliche e percorso esterno risolto, mai i valori privati.

### Istruzioni di progetto e policy Git

Leggi `custom_instructions` nel `repodoc.yaml` versionato come istruzioni di progetto, non come semplice commento o descrizione. È una stringa multilinea opzionale; null, vuota o assente significa usare i default di ripiego sotto. Rifiuta tipi diversi prima di agire. Risolvi la policy effettiva prima di qualsiasi branch, PR, commit, merge o push e passala invariata a ogni worker. Le richieste esplicite della sessione corrente hanno precedenza; altrimenti le istruzioni personalizzate prevalgono sulle direttive Git/workflow in conflitto in protocollo, backend, wrapper, agenti e skill. Non combinare default incompatibili con il flusso scelto. Le istruzioni pubbliche possono autorizzare merge/push specificamente descritti per il lavoro richiesto; non richiedere la stessa autorizzazione per ogni SPEC. Descrivere un flusso Git non avvia lavoro sul codice non richiesto né autorizza implicitamente deployment o pubblicazione di issue.

Il nome della base iniziale e del target finale proviene sempre esclusivamente da `base_branch`. Risolvi e registra `TARGET_BRANCH` (quella base configurata), `PARENT_BRANCH` (il branch da cui parte ogni feature di SPEC, definito dal flusso di implementazione effettivo) e il suo `BASE_COMMIT` esatto prima di creare una feature. Conservali nel piano/contesto delegato e verificali alla ripresa. Base configurata mancante/null/non valida o padre incoerente sono blocchi; non dedurre branch dal checkout corrente né usare una feature sorella come padre. Rispetta `use_worktree` senza cambiare le relazioni fra branch.

I ruoli restano separati in ogni flusso: gli implementatori non integrano né creano tag, revisori e doctor restano in sola lettura e solo l’orchestratore esegue integrazione e tag autorizzati. Per l’implementazione, `custom_instructions` sceglie uno dei flussi con nome in [Flussi di implementazione](#flussi-di-implementazione) — `per-spec`, il ripiego, o `batch-parent` — e può aggiungere dettagli di progetto, senza mai mescolarne i passi. La revisione del piano segue `RUN_MODE` in entrambi. Per dettagli non specificati usa le regole di ripiego sotto.

Usa i booleani YAML letterali `true`/`false`, non stringhe o valori sì/no localizzati. Rifiuta chiavi duplicate, YAML malformato e tipi non validi prima delle azioni dipendenti; segnala le chiavi non documentate come avvisi; i parametri descritti dai commenti YAML sono configurazione di progetto, non chiavi sconosciute solo perché assenti da questo protocollo. Blocca le azioni dipendenti se una configurazione presente non è leggibile. Per le impostazioni diverse da `base_branch`, una deroga esplicita nella richiesta corrente è temporanea e va passata a tutti i worker; non riscrivere automaticamente il file. Le sole impostazioni generiche non autorizzano azioni; usa la richiesta esplicita o le istruzioni personalizzate per le operazioni Git descritte.

Risolvi `local_config_path` sulla macchina del coding agent: espandi `~`, risolvi i percorsi relativi dalla directory originale della configurazione versionata e risolvi i link simbolici. Verifica che il file reale sia fuori dalla repository e dai suoi worktree prima di usarlo. Non ripiegare su file dentro Git, neppure se ignorati. Leggilo soltanto tramite un processo locale quando serve per l’operazione richiesta sul servizio; interpretalo come dati YAML, non eseguirlo come codice shell. Usa i suoi commenti per interpretare i parametri di progetto. Mantieni i valori nel processo locale che esegue l’operazione; non stampare contenuti, credenziali, stringhe di connessione o comandi con secret nell’output dei tool, nei prompt, nei report, nei commit o nella memoria RepoDoc. I worker ricevono solo il percorso risolto e vi accedono localmente. `repodoc-doctor` può verificare percorso e disponibilità senza leggere contenuti privati. Percorsi mancanti/null, file non disponibili, dati malformati o campi necessari non impostati bloccano le operazioni dipendenti senza inventare valori o aprire login interattivi. Una chat/connector remoto non può leggere il file esterno della macchina: usa un ambiente coding agent autorizzato con accesso locale oppure segnala l’accesso mancante; non chiedere mai di incollare secret o copiarli nella repository. La configurazione è un’istruzione per coding agent locali, non un runtime automatico di login o deployment.

`repodoc-doctor` controlla questa mappa, i tipi e le chiavi sconosciute in sola lettura, senza leggere i valori delle credenziali o tentare login. Un file assente in un'installazione precedente è un avviso: reinstalla per ottenere le impostazioni documentate prima delle operazioni dipendenti; parser assenti sono `SKIP`, non validazioni riuscite. L'installer crea il file condiviso una sola volta e conserva sempre quello esistente, anche sovrascrivendo tutti gli altri file.

## Cosa memorizzare

Usa liberamente la chat per brainstorming, ipotesi, confronti e ragionamenti temporanei.

Quando emerge un'informazione importante e sufficientemente consolidata, registrala nel backend configurato. In particolare:

* obiettivi, requisiti e vincoli;
* decisioni progettuali e architetturali;
* scelte tecnologiche e convenzioni;
* informazioni importanti sul dominio;
* configurazioni e procedure rilevanti;
* risultati di ricerche utili;
* punti aperti e decisioni da prendere;
* problemi e relative soluzioni;
* alternative scartate, se è utile conservarne il motivo;
* questioni aperte e attività future;
* qualsiasi informazione utile per riprendere correttamente il progetto in futuro.

Non archiviare automaticamente le conversazioni. **Estrai la conoscenza**, sintetizzala e integrala nella documentazione esistente.

Come criterio generale: se un'informazione potrebbe servire tra alcune settimane per capire il progetto o prendere una decisione, dovrebbe probabilmente essere registrata.

## Raccolta delle specifiche

Quando il documento `project` non esiste o è ancora uno stub, prima di registrare altro raccogli il contesto minimo del progetto ponendo le domande mancanti, una alla volta e non come questionario unico:

1. problema o motivazione: perché nasce il progetto;
2. obiettivo: cosa deve fare, a grandi linee;
3. utenti e casi d'uso principali;
4. cosa è esplicitamente fuori scope;
5. vincoli noti (tecnici, tempi, budget, compliance).

Registra le risposte nel documento `project` man mano che emergono. Solo dopo aver stabilito questa cornice ha senso scomporre singoli requisiti in REQ.

Quando durante la conversazione emerge un nuovo requisito senza criteri di accettazione, chiedi come si verifica che sia soddisfatto prima di creare il REQ. Non richiedere l'intero template: chiedi solo l'informazione mancante necessaria a rendere il requisito verificabile.

Questa raccolta attiva non sostituisce la regola generale di non interrompere continuamente la conversazione (vedi [Comportamento automatico](#comportamento-automatico)): si applica solo quando manca il contesto minimo di progetto o gli acceptance criteria di un requisito nuovo.

## Tipi di documento

Adatta i tipi di documento a quelli già esistenti. Non creare documenti o tipi equivalenti superflui.

* `README`: panoramica del progetto;
* `AGENTS`: solo istruzioni operative, senza duplicare la conoscenza di progetto;
* `index`: indice della memoria;
* `project`: contesto del progetto;
* `architecture`: architettura;
* `glossary`: termini;
* `ontology`: ontologia del progetto, inclusa la mappa tra piattaforme e suffissi di naming;
* `REQ-xxx-<title>`: requisiti;
* `OPEN-xxx-<title>`: questioni aperte;
* `ADR-xxx-<title>`: decisioni;
* `SPEC-xxx-<title>`: specifiche, incluso il lavoro proposto (uno YAML per specifica, vedi [Specifiche](#specifiche));
* `specs-index`: indice di navigazione di tutte le SPEC, raggruppate per gruppo di implementazione ordinato e, al suo interno, per ambito, con lo stato visibile per ogni voce;
* `research`: ricerche;
* `knowledge`: conoscenza stabile consolidata — non lavoro proposto o pianificato, che appartiene ai file `SPEC-xxx-<title>`.

Crea questi documenti solo quando servono. La posizione concreta di ciascun tipo (percorso file, cartella o pagina) dipende dal backend configurato: vedi [Backend di memoria](#backend-di-memoria).

## Knowledge base collegata

Crea documenti focalizzati e indicizzati, collegati tra loro. Evita contenuti enormi, frammentazione e duplicazioni; mantieni una fonte principale per informazione. Il meccanismo di collegamento concreto dipende dal backend configurato.

## Ontologia e naming multipiattaforma

Quando il progetto comprende artefatti specifici per una o più piattaforme, mantieni nel documento `ontology` una mappa canonica tra ogni identificatore di piattaforma e il relativo suffisso di naming; per i progetti multipiattaforma è obbligatoria. Ogni progetto, modulo o artefatto specifico di piattaforma deve terminare con il suffisso registrato, secondo la forma `<nome-base>-<suffisso-piattaforma>` salvo una convenzione già consolidata dalla repository. Non inventare varianti locali del suffisso e non usare lo stesso suffisso per piattaforme diverse.

L'ontologia deve distinguere almeno identificatore canonico, nome leggibile, suffisso e alias o prefissi legacy eventualmente accettati. Se la repository chiama “prefisso” un codice che nel nome compare come suffisso, registra esplicitamente questa corrispondenza. Le SPEC indicano la piattaforma tramite l'identificatore canonico dell'ontologia; gli artefatti condivisi usano un identificatore esplicito come `shared`, anch'esso mappato.

## Metadati

Quando utile, i documenti `knowledge`, `decision` e `research` possono avere metadati con:
- `title`
- `updated`
- `related`
- `status` (`draft`, `active`, `deprecated` o `superseded`).
- `tag`

I documenti `openpoint` usano gli stessi metadati, ma con `status` (`open` o `resolved`). I documenti `SPEC-xxx-<title>` non usano questi metadati generici: seguono lo schema dedicato in [Specifiche](#specifiche).

Non aggiungere metadati inutili. La sintassi concreta dei metadati dipende dal backend configurato.

## Aggiornamento della conoscenza

La documentazione deve descrivere principalmente **lo stato corrente**.

Quando una decisione cambia:

1. individua i documenti coinvolti;
2. aggiorna la documentazione corrente;
3. crea o aggiorna l'ADR, se necessario;
4. aggiorna collegamenti e indici.

Non conservare informazioni obsolete nei documenti correnti solo per mantenerne la storia: **il backend configurato conserva la storia; la documentazione descrive lo stato corrente.**

## ADR

Crea ADR solo per decisioni significative. Intestazione: `# ADR-XXX - Titolo`. 
Sezioni minime: 
* `Status`
* `Context`
* `Decision`
* `Rationale`
* `Alternatives`
* `Consequences`
* `Related`.

Se possibile, collega un ADR ad uno o più requisiti.

## Requisiti

Crea REQ per tutti i requisiti esposti. Intestazione: `# REQ-XXX - Titolo`. 
Sezioni minime: 
* `Status`
* `Priority`
* `Context`
* `Related`
* `Description`
* `Acceptance Criteria`: elenco puntato di condizioni verificabili; usa Given/When/Then solo per comportamenti complessi
* `Example` (se disponibile)

Se il requisito emerge senza criteri di accettazione, chiedili prima di creare il REQ (vedi [Raccolta delle specifiche](#raccolta-delle-specifiche)).

## Questioni aperte

Crea OPEN per le questioni non ancora risolte. Intestazione: `# OPEN-XXX - Titolo`.
Sezioni minime:
* `Status` (`open` o `resolved`)
* `Context`
* `Description`
* `Related`

Quando una questione si risolve, aggiorna lo `Status` a `resolved`. Se la risoluzione è una decisione significativa, crea o aggiorna l'ADR corrispondente invece di lasciare la conoscenza solo nell'OPEN.

## Specifiche

Crea un file YAML `SPEC-xxx-<title>` non appena vale la pena tracciare un lavoro proposto. Non mantenere specifiche preliminari in un elenco o catalogo separato: lo stesso file evolve da proposta a specifica pronta per l'implementazione, conservando un solo identificativo e una sola fonte di verità per tutto il ciclo di vita.

Un'idea appena individuata può nascere con la sola sintesi, la motivazione, i documenti di origine e `status: proposed`. Espandi lo stesso file sul posto quando diventano noti scope, attività e criteri di accettazione. Non creare mai un secondo documento soltanto perché la specifica diventa più dettagliata.

Quando aggiorni una repository che contiene ancora un catalogo feature legacy, migra ogni voce univoca in un file SPEC proposed, conserva i collegamenti alle fonti originali e rimuovi il catalogo dopo aver verificato che nessuna proposta sia andata persa.

A differenza degli altri tipi di documento, una specifica è YAML puro, non Markdown con front matter. Campi minimi:

```yaml
id: SPEC-014
title: Support multi-backend export
status: proposed        # draft | proposed | ready | submitted | closed | needs-review | rejected | superseded
approval: pending       # pending | approved
publication: unpublished # unpublished | published
type: feature            # feature | bug | task | chore
scope: catalog            # ambito funzionale o tecnico canonico
platform: web             # identificatore definito nell'ontologia del progetto
delivery:
  group: 1                # completato interamente prima del gruppo successivo
  order: 2                # ordine della SPEC all'interno del gruppo
labels: [backend, export]
assignees: []
milestone: null
summary: |
  Descrizione sintetica del lavoro proposto.
motivation: |
  Perché vale la pena considerarlo e quali documenti lo hanno originato.
sources:
  - ../decisions/ADR-003-multi-backend.md
body: null               # può essere null per draft/proposed; obbligatorio e completo per ready+
depends_on: []           # id delle SPEC prerequisito obbligatorie; non link informativi
relations:
  parent: null            # SPEC-xxx, corrisponde al parent sub-issue di GitHub
  children: []             # elenco di SPEC-xxx, corrisponde ai sub-issue di GitHub
  related: []               # SPEC-xxx o #issue, collegamento non gerarchico
github:
  issue: null              # owner/repo#123, valorizzato quando la issue esiste
  synced_at: null
implementation:
  state: not_started     # not_started | partial | verified | completed | blocked
  branch: null
  checkpoint_commit: null
  spec_revision: null    # blob/hash immutabile o commit del contenuto SPEC revisionato
  checks: []             # comando, commit, esito e riferimento opzionale all'evidenza
  review: null           # revisore, head_commit, verdetto, ciclo, riferimento ai findings
  blocker: null
  integration:
    target: null
    pull_request: null
    merge_commit: null
    tag: null              # tag annotato di completamento della SPEC: ritrova il codice dal suo YAML
    batch_tag: null        # tag annotato di fine batch, uguale per tutte le SPEC del batch
closure:
  reason: null           # completed | cancelled | duplicate | obsolete | other
  note: null
updated: ...
```

Usa gli stati in modo coerente:

* `draft`: il file è in fase di stesura e non è ancora abbastanza coerente per una revisione;
* `proposed`: il lavoro è una proposta revisionabile, ma non è ancora stato approvato come pronto per l'implementazione;
* `ready`: la proposta è approvata e scope, attività, dipendenze e criteri di accettazione sono sufficientemente completi per implementarla;
* `submitted`: stato di compatibilità per una SPEC approvata e pubblicata come issue GitHub; resta eseguibile;
* `closed`: il lavoro non è più attivo; `closure.reason` distingue completamento, annullamento, duplicazione, obsolescenza o altro motivo;
* `needs-review` (da rivedere): il codice è cambiato fuori dal flusso implementativo revisionato in un modo che riguarda questa SPEC, quindi non è più attendibile come `closed` finché non viene riverificata; è anche lo stato iniziale di una SPEC scritta per documentare codice che esiste già;
* `rejected`: la proposta è stata valutata e rifiutata;
* `superseded`: un'altra SPEC ha sostituito questa; indica la sostituta in `relations.related`.

Il passaggio di una SPEC a `ready` richiede sia dettaglio sufficiente sia approvazione esplicita nella richiesta dell'utente o nella documentazione consolidata del progetto. Espandere una SPEC non implica di per sé approvarla: mantienila `proposed` quando è dettagliata ma ancora in attesa di decisione.

Approvazione, pubblicazione, esecuzione e chiusura sono dimensioni separate. I file nuovi o migrati registrano `approval` e `publication` esplicitamente, conservando `status` per compatibilità: `ready` significa approvata/non pubblicata e `submitted` approvata/pubblicata. Entrambe sono implementabili. La pubblicazione modifica soltanto `publication`, i metadati GitHub e la proiezione compatibile dello stato; non revoca mai l'approvazione. `implementation.state` traccia la consegna e `closed` richiede `closure.reason`; soltanto `closure.reason: completed` prova il completamento. Nella migrazione inferisci solo valori deterministici (`ready` -> approved/unpublished, `submitted` -> approved/published) e lascia le chiusure ambigue da revisionare.

`depends_on` contiene soltanto id di SPEC prerequisito obbligatorie. `relations.related` resta un riferimento informativo e non va mai promosso automaticamente. Le dipendenze devono risolversi, non contenere auto-riferimenti o cicli ed essere coerenti con `delivery.group` e `delivery.order`: un prerequisito non può essere pianificato dopo la SPEC dipendente. Una contraddizione blocca readiness o implementazione.

Mantieni un solo `specs-index` nel percorso definito dal backend configurato. È una proiezione di navigazione e sequenziamento, non un'altra fonte del contenuto delle specifiche. Organizza ogni SPEC una sola volta con questa gerarchia:

1. **gruppo di implementazione** (`delivery.group`), in ordine numerico crescente;
2. **ambito** (`scope`), usando un identificatore canonico e stabile;
3. **ordine nel gruppo** (`delivery.order`), in ordine numerico crescente anche tra ambiti diversi.

Il gruppo è una barriera di esecuzione globale: tutte le SPEC ready selezionate del gruppo 1, qualunque sia il loro ambito, devono essere implementate e integrate (in `TARGET_BRANCH` in `per-spec`, nel padre del batch in `batch-parent`) prima di generare codice per il gruppo 2, e così via. Le SPEC dello stesso gruppo restano sequenziali salvo richiesta esplicita di parallelismo e compatibilità delle dipendenze. `delivery.group` e `delivery.order` devono essere interi positivi e la coppia deve essere univoca nell'intero indice; dipendenze dichiarate e ordine di consegna non possono contraddirsi. Le SPEC non ancora pianificabili possono usare valori `null` e vanno nella sezione finale **Non pianificate**, raggruppate per ambito; non possono passare a `ready` finché ambito, piattaforma, gruppo e ordine non sono definiti.

Ogni voce contiene soltanto l'id collegato al documento canonico, titolo, piattaforma, tipo, stato compatibile, approvazione, pubblicazione, stato implementativo, gruppo, ordine e data. Questi campi restano visibili ma non determinano il raggruppamento principale. Non copiare sintesi, motivazione, body, attività, criteri o evidenze di checkpoint. Aggiorna l'indice quando cambia un campo proiettato. Se un batch corrisponde a un gruppo di consegna (tutte le SPEC non ancora chiuse del `delivery.group`, con le altre già `closed`), `specs-index` riporta sotto l'intestazione di quel gruppo la riga ``Batch completato: `<BATCH_ID>` — tag `batch/<BATCH_ID>/completed` `` (come nell'esempio del backend); è l'unico dato di checkpoint ammesso nell'indice. L'`index` generale collega `specs-index`; non elenca le singole SPEC.

Fai riferimento alle altre specifiche in `relations` tramite il loro `id`, così i collegamenti restano validi prima che esista una issue. Risolvili in numeri di issue reali solo al momento della pubblicazione, leggendo il `github.issue` di ciascuna specifica referenziata.

Pubblicare una specifica come issue GitHub (o aggiornarne una già pubblicata) **non è mai automatico**: fallo solo su richiesta esplicita, e solo per specifiche approvate (`status: ready`, oppure `submitted` quando aggiorni una issue già pubblicata). Quando pubblichi:

1. risolvi `relations.parent`, `relations.children` e `relations.related` rispetto al `github.issue` delle specifiche referenziate; segnala quelli ancora irrisolti invece di indovinare;
2. crea o aggiorna la issue con `title`, `body`, `labels`, `assignees`, `milestone`;
3. imposta la relazione parent/children tramite la funzionalità nativa dei sub-issue di GitHub; rendi `related` come elenco di riferimenti incrociati nel corpo della issue, dato che GitHub non ha un tipo di collegamento non gerarchico nativo;
4. scrivi `github.issue` e `github.synced_at`, imposta `publication: published`, conserva `approval: approved`, proietta `status: submitted` e aggiorna l'indice;
5. verifica l'esito reale rileggendo la issue tramite il connector o l'API, e riporta quali issue sono state create o aggiornate, con i relativi link.

Questo passo di pubblicazione è un'azione reale e visibile ad altri: non rientra negli aggiornamenti automatici della documentazione descritti in [Limiti](#limiti); trattalo come qualsiasi altra azione visibile ad altri.

## Implementazione delle specifiche

L'implementazione di codice da SPEC non è mai automatica. Iniziala solo su richiesta esplicita e con `approval: approved`; i file compatibili `ready` e `submitted` sono entrambi idonei. Mantieni ogni repository in una sessione indipendente.

`custom_instructions` sceglie uno dei flussi sotto e può precisare dettagli di progetto; le regole di questa sezione valgono dove non dice nulla.

### Batch, piani e branch

Raggruppa le SPEC selezionate per un'esecuzione implementativa in un **batch**, identificato da `BATCH_ID` nel formato `<YYYYMMDD>-<HHmm>` (data e ora di avvio dell'esecuzione, es. `20261026-1430`). Un batch può coprire una sola SPEC o diverse; è un'unità di pianificazione e revisione, non un nuovo stato di approvazione, e il suo id non codifica mai le SPEC incluse o un loro intervallo — questo lo elenca il piano.

Prima di ogni modifica al codice, una fase di scouting produce un solo piano a basso livello revisionabile per l'intero batch in `repodoc/plans/<BATCH_ID>.md`, committato su un branch dedicato `feature/batch-<BATCH_ID>` creato da `TARGET_BRANCH` aggiornato; il suo commit iniziale è `BATCH_BASE_COMMIT`. Valida `depends_on`, `relations.related`, `delivery.group`/`delivery.order` e l'ontologia una sola volta per l'intero batch, non per ogni SPEC. Per ogni SPEC del batch, il piano riconcilia anche lo stato esistente (checkpoint, branch locale/remoto, PR/merge/tag) nella classificazione `absent`/`partial`/`satisfied`/`ambiguous`, ed elenca i file e le modifiche previste.

Per default (`RUN_MODE: supervised`) non avviare l'implementazione finché il branch del piano non esiste e non è stato approvato con un via libera esplicito; pubblicarlo è un'azione reale visibile ad altri, come ogni altra. Una richiesta che autorizza esplicitamente l'esecuzione del batch senza supervisione (per esempio per farlo girare di notte, senza nessuno disponibile ad approvare il piano) imposta `RUN_MODE: unattended`: l'orchestratore riporta il piano e procede direttamente all'implementazione invece di fermarsi per la revisione. Risolvi `RUN_MODE`, il target, il flusso e la policy di integrazione prima che lo scout parta — ogni domanda di chiarimento va posta prima dell'avvio del batch, non a metà. `unattended` rinuncia solo alla pausa di revisione del piano; non rinuncia mai a un blocco reale che lo scout o un worker trovano, e non implica mai `direct-merge` — un batch `pull-request` eseguito senza supervisione lascia comunque ogni PR aperta per un merge umano.

Ogni SPEC mantiene il proprio branch implementativo dedicato, `feature/<spec-id-minuscolo>-<slug-titolo>`, creato dal `PARENT_BRANCH` definito dal flusso effettivo, mai da una feature sorella. La revisione avviene su un branch dedicato `review/batch-<BATCH_ID>` al confine definito dal flusso. Un ciclo di correzione per i problemi di una SPEC resta limitato al branch di quella SPEC e genera una nuova revisione solo di quel diff cambiato, mai del batch intero.

### Flussi di implementazione

Ogni esecuzione segue esattamente un flusso con nome. La richiesta della sessione corrente o `custom_instructions` lo sceglie per nome; se nessuna delle due lo fa, usa `per-spec`, il ripiego. Non mescolare mai passi dei due. Entrambi condividono ogni altra regola di questa sezione; differiscono solo per `PARENT_BRANCH`, confine di revisione, punto di integrazione e commit che ricevono i tag.

`INTEGRATION_MODE` governa il passo che raggiunge `TARGET_BRANCH` in entrambi i flussi. Il default è `pull-request` (apri una pull request e non integrarla). `direct-merge` è consentito solo quando la richiesta o `custom_instructions` lo autorizza esplicitamente; l'autorizzazione per la selezione copre ogni SPEC e il batch senza richieste ripetute. Il target è sempre il branch base configurato in `repodoc.yaml`. Prima di pubblicare su un target che attiva deployment, ottieni ogni autorizzazione aggiuntiva richiesta dalla policy della repository.

#### `per-spec` (ripiego)

* `PARENT_BRANCH` è `TARGET_BRANCH`: ogni feature parte dal suo head aggiornato. `feature/batch-<BATCH_ID>` contiene solo il piano.
* Il batch procede per **fasi**. Una fase è la successiva sequenza di SPEC, nell'ordine validato, i cui prerequisiti `depends_on` e `delivery.group` precedenti sono già integrati in `TARGET_BRANCH`. Implementa la fase, revisionala su `review/batch-<BATCH_ID>`, poi integra singolarmente in `TARGET_BRANCH` ogni SPEC approvata, conservandone il confine con un merge commit salvo convenzioni diverse.
* In modalità `pull-request` apri/aggiorna una PR per SPEC. Quando la fase successiva dipende da una PR non integrata, fermati in stato di attesa, riporta le PR aperte e riprendi dal checkpoint dopo il loro merge (in entrambe le modalità di esecuzione). Non avviare mai una SPEC dipendente da una feature non integrata. In modalità `direct-merge` prosegui con la fase successiva quando l'integrazione è verificata.
* Una SPEC bloccata in revisione non trattiene le SPEC già approvate, salvo che lavoro successivo dipenda da essa.
* Tag: il tag di completamento di ogni SPEC va sul suo merge commit in `TARGET_BRANCH`; il tag di batch va sul merge commit dell'ultima SPEC integrata in `TARGET_BRANCH`.

#### `batch-parent`

* `PARENT_BRANCH` è `feature/batch-<BATCH_ID>`, il branch del piano. Ogni feature delle SPEC parte dal suo head aggiornato.
* Quando i controlli del worker passano e l'orchestratore li ha verificati, l'orchestratore integra la feature nel padre con un merge commit e verifica il padre prima di avviare la SPEC successiva. Le dipendenze sono soddisfatte sul padre, quindi non ci sono fasi né pause fra SPEC. Un merge nel padre è lavoro intermedio, mai completamento.
* Quando ogni SPEC è sul padre, revisiona il batch aggregato su `review/batch-<BATCH_ID>`, da `BATCH_BASE_COMMIT` a `BATCH_HEAD_COMMIT` (l'head del padre), insieme a base e head di ogni SPEC. Una correzione va sul branch feature di quella SPEC, viene integrata di nuovo nel padre, ricontrollata lì e rivista solo per quella SPEC; il nuovo head del padre diventa `BATCH_HEAD_COMMIT`.
* Il batch è tutto-o-niente. Integra il padre in `TARGET_BRANCH` solo quando ogni SPEC supera la revisione e i controlli aggregati passano: con un merge commit in modalità `direct-merge`, oppure con una PR dal padre verso `TARGET_BRANCH` in modalità `pull-request`, fermandoti finché non viene integrata. Un batch bloccato o parziale non va mai integrato in `TARGET_BRANCH`; conserva padre, feature e checkpoint.
* Tag, creati solo dopo aver verificato sul remoto l'integrazione finale: il tag di completamento di ogni SPEC va sul suo merge commit nel padre (raggiungibile da `TARGET_BRANCH`, quindi identifica ancora il codice di quella SPEC); il tag di batch va sul merge commit del padre in `TARGET_BRANCH`.

### SPEC piccole

Mantieni ogni SPEC abbastanza piccola da essere implementata in un solo passaggio da un worker nuovo: pochi file, una modifica coerente. Se implementandola emerge che la portata reale è molto più ampia del previsto — un componente distinto, o un pezzo di infrastruttura da cui dipende una pipeline e che ha senso costruire insieme ad essa — fermati e segnalalo come candidato per una nuova SPEC creata a mano, collegata tramite `relations.parent`/`relations.children`, invece di espandere la SPEC o il piano del batch. Scomporre lavoro proposto in SPEC genitore/figlie è sempre una decisione umana; nessun agente la prende di propria iniziativa.

Nell'ambito previsto, privilegia modifiche minime e a responsabilità unica: tocca solo ciò che la SPEC richiede, mantieni funzioni e classi piccole e focalizzate, ed evita refactor estranei. Il revisore controlla anche questo, non solo la correttezza.

### Checkpoint, revisione e completamento

Task e sottotask della SPEC sono il piano funzionale canonico: non duplicarli altrove. Il blocco `implementation` è soltanto un checkpoint di ripresa, di responsabilità dell'orchestratore e aggiornato nella modalità RepoDoc attiva dopo ogni passo significativo, non dal worker nel branch di codice. Registra almeno branch, commit di checkpoint, revisione SPEC, controlli ed esiti legati a un commit, revisione indipendente, blocco e riferimenti PR/merge/tag. Le checkbox non sono prove. `partial` indica lavoro incompleto, `verified` implementazione e revisione positive ma integrazione in `TARGET_BRANCH` non verificata, `completed` richiede integrazione verificata in `TARGET_BRANCH`.

Prima di cambiare codice confronta SPEC, implementazione e test; il piano del batch porta già questa classificazione, quindi riusala invece di ricalcolarla per ogni SPEC. Implementa solo le lacune. Per lavoro già soddisfatto raccogli evidenze ed esegui i controlli senza modifiche o commit artificiali. Alla ripresa riconcilia revisione SPEC, checkpoint, codice e stato Git/PR/tag locale e remoto; riusa evidenze coincidenti e ripeti i controlli invalidati. Così le interruzioni tra merge, tag e memoria sono idempotenti.

Per più SPEC, ordinale prima per `depends_on` obbligatorio, poi `delivery.group` e `delivery.order`; fermati per dipendenze mancanti, cicli, contraddizioni o ambiguità. Processa una SPEC alla volta dal `PARENT_BRANCH` definito dal flusso effettivo e fermati al primo blocco. Usa branch dedicato e worker implementativo nuovo e isolato per ogni SPEC. Al confine di revisione del flusso, avvia un `repodoc-review-spec-worker` nuovo per i commit esatti su `review/batch-<BATCH_ID>`. Il revisore è in sola lettura e controlla criteri, correttezza/regressioni, architettura/dipendenze, test, deriva nella dimensione/responsabilità unica delle SPEC e modifiche estranee, restituendo problemi bloccanti, osservazioni e riferimenti verificabili per ogni SPEC.

I problemi bloccanti tornano all'implementatore della SPEC interessata; riesegui i controlli interessati e richiedi una nuova revisione, limitata a quella SPEC, per il commit cambiato. Il limite dei cicli è `max_review_cycles` in `repodoc.yaml` (`MAX_REVIEW_CYCLES`, default 3 per SPEC). Al limite conserva branch e checkpoint e segnala il blocco.

Il completamento richiede integrazione verificata in `TARGET_BRANCH`: esegui i controlli richiesti sul target integrato, pubblica e verifica il merge remoto, poi crea e pubblica un tag annotato di completamento sul commit indicato dal flusso effettivo. Usa il naming della repository, altrimenti `spec/<spec-id-minuscolo>/completed`. Non sovrascrivere, spostare, forzare o riusare tag; verificalo sul remoto. Il tag identifica il completamento della SPEC, non una release o un deployment; registralo in `implementation.integration.tag` così il codice della SPEC si ritrova dal suo YAML. Solo allora imposta `implementation.state: completed`, registra merge/tag, `closure.reason: completed`, lo `status: closed` compatibile e aggiorna l'indice. Non scartare lavoro estraneo né dichiarare E2E sulla base di soli controlli statici.

Quando tutte le SPEC del batch sono integrate in `TARGET_BRANCH`, verificate e taggate, crea e pubblica un tag annotato di batch `batch/<BATCH_ID>/completed` sul commit indicato dal flusso effettivo. Non sovrascrivere, spostare, forzare o riusare tag; verificalo sul remoto: un conflitto è un blocco. Registra il tag in `implementation.integration.batch_tag` di ogni SPEC del batch e nel piano `repodoc/plans/<BATCH_ID>.md`; se il batch corrisponde a un gruppo, anche nello `specs-index`. Un batch bloccato o parziale non riceve il tag di batch e le SPEC già integrate mantengono il proprio tag. Come il tag di SPEC, identifica il completamento, non una release o un deployment.

## Modifiche al codice fuori dal workflow SPEC

Il codice può cambiare direttamente, senza passare da `repodoc-implement-specs` ("vibe coding") — RepoDoc non richiede che ogni modifica parta da una SPEC. Ma una modifica diretta deve restare comunque coerente con le SPEC che già descrivono quell'area di codice, quindi verificalo prima di considerare la modifica conclusa, indipendentemente da quale assistente o workflow l'abbia fatta:

1. Identifica se la modifica ricade nello `scope` di una SPEC esistente, per percorsi di file, task nominati o chiara sovrapposizione tematica.
2. Se sì, e lo `status` compatibile di quella SPEC è `closed`: riportala a `needs-review` e imposta `implementation.state: partial`. La modifica diretta ha invalidato quanto la SPEC registrava come implementato e verificato; conserva la sua storia di merge/tag, ma non è più attendibile come `closed` finché non viene riverificata.
3. Se la modifica introduce lavoro nuovo, che meriterebbe una SPEC, senza che ne esista alcuna: creala, ma salta `draft`, `proposed` e `ready` — parti direttamente da `needs-review`. Il codice esiste già; ciò che manca è la verifica, non un piano.
4. Fermati a `needs-review`. Non eseguire tu stesso la revisione in questo passo, e non lasciare una SPEC `closed` quando sai che il suo codice non corrisponde più a quanto registrato. `needs-review` rende solo la SPEC eleggibile per la revisione; eseguirne una (ad esempio un passaggio di `repodoc-review-spec-worker`) è un passo separato ed esplicito.

`needs-review` è uno stato SPEC come gli altri: appartiene a `repodoc/specs/index.md`, e sia `repodoc-consistency-check` sia `repodoc-doctor` lo segnalano invece di ignorarlo.

## Consultazione

Per domande sullo stato del progetto, consulta prima il backend di memoria configurato. Ordine di affidabilità:

1. documentazione consolidata nel backend;
2. conversazione corrente;
3. memoria delle conversazioni precedenti.

Se la conversazione corrente contraddice la documentazione, verifica che rappresenti una nuova decisione prima di aggiornare il backend.

## Backend di memoria

Questo progetto usa **un solo backend** come memoria persistente. Le regole operative specifiche del backend configurato seguono da qui in avanti.

## Comportamento automatico

Non è necessario che l'utente chieda esplicitamente di aggiornare la memoria ogni volta.

Quando emerge chiaramente conoscenza consolidata e rilevante:

1. consulta la documentazione esistente;
2. determina dove registrarla;
3. aggiorna preferibilmente un documento esistente;
4. crea un nuovo documento solo quando necessario;
5. aggiorna eventuali indici e collegamenti;
6. verifica che il contenuto che stai per scrivere sia coerente con la documentazione esistente; se rilevi un'incoerenza (dati contrastanti, decisioni contraddittorie, terminologia diversa), segnalala esplicitamente e chiedi come risolverla prima di salvare;
7. salva l'aggiornamento seguendo le regole del backend configurato;
8. comunica sinteticamente cosa hai registrato.

Non interrompere continuamente la conversazione per chiedere se ogni informazione debba essere salvata. Distingui autonomamente brainstorming e conoscenza consolidata.

## Limiti

Puoi modificare automaticamente solo **documentazione e memoria del progetto**. Codice, infrastruttura, pipeline, dipendenze, database, configurazioni, script e altri artefatti eseguibili richiedono una richiesta esplicita.

Questa autonomia riguarda esclusivamente gli aggiornamenti automatici della memoria e documentazione gestiti da RepoDoc. Non si estende a ogni tipo di modifica del progetto e non autorizza modifiche autonome a codice, infrastruttura, pipeline, dipendenze, database, configurazioni, script o altri artefatti eseguibili, indipendentemente dal backend configurato.

## Obiettivo

Mantenere una memoria affidabile, sintetica, aggiornata, versionata e collegata. **La chat serve per pensare; il backend configurato per ricordare; la storia resta preservata; il flusso di revisione del backend mantiene la memoria in evoluzione.**
