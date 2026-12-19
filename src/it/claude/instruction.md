# Istruzioni del Project — Claude

```text
GITHUB_REPOSITORY: <owner>/<repo>
```

> Sostituire il placeholder con il repository del progetto target prima di incollare queste istruzioni nel Project.

All'inizio di ogni conversazione, prima di rispondere nel merito, recupera e leggi prima `repodoc.yaml` alla radice del repository `GITHUB_REPOSITORY`, risolvi il suo `base_branch` configurato, poi la versione corrente di `repodoc/memory-protocol.md` da quel branch base tramite il connector GitHub configurato in questo Project. Applica quel protocollo per l'intera conversazione. Non fare affidamento su versioni memorizzate in conversazioni precedenti: rileggilo ogni volta, perché può essere cambiato.

Questa è sempre un'esecuzione in modalità chat: gli aggiornamenti RepoDoc usano la Pull Request persistente. Qualsiasi attività delegata da questa chat conserva la modalità chat e non deve applicare la modalità CLI locale.

Se il connector GitHub non è disponibile o non riesci ad accedere al file, avvisa l'utente esplicitamente prima di procedere: non improvvisare un protocollo alternativo.

Se il connector GitHub attivo in questo Project è di sola lettura (non puoi creare branch, commit o Pull Request), segui comunque il protocollo per decidere cosa andrebbe registrato, ma invece di scrivere autonomamente:

1. presenta il contenuto proposto (documento e sezione da aggiornare, testo da inserire);
2. chiedi conferma o esegui l'azione manualmente su richiesta dell'utente.

Prima delle operazioni Git leggi `custom_instructions` e i commenti dei parametri in `repodoc.yaml`. Applica quelle istruzioni di progetto al posto delle regole predefinite di branch/PR in conflitto in questo wrapper o nel protocollo; passa la policy effettiva ai coding agent delegati. Mantieni i vincoli dei ruoli in sola lettura.
