<!--
Bozza. Nel repository target, il contenuto di questo file va copiato in
`.github/copilot-instructions.md` alla radice del repository (accanto a `repodoc/memory-protocol.md`).

Nota: determina la modalità dall'ambiente che origina il lavoro. Copilot CLI modifica il working
tree e il branch attivi senza creare branch, commit, push o PR. Copilot Chat/Coding Agent usa la
PR RepoDoc persistente. Una delega avviata dalla chat conserva la modalità chat.
-->

# Memoria persistente — GitHub Copilot

Prima di iniziare qualsiasi lavoro su questo repository, leggi `repodoc/memory-protocol.md` e segui il protocollo di memoria persistente che descrive per l'intera sessione.

Applica la modalità di scrittura CLI o chat definita nella sezione GitHub del protocollo.

Rileggilo se il file risulta cambiato rispetto all'ultima sessione: descrive lo stato corrente del protocollo, non va assunto da memoria.

Prima delle operazioni Git leggi `custom_instructions` e i commenti dei parametri in `repodoc.yaml`. Applica quelle istruzioni di progetto al posto delle regole predefinite di branch/PR in conflitto in questo wrapper o nel protocollo; passa la policy effettiva ai coding agent delegati. Mantieni i vincoli dei ruoli in sola lettura.
