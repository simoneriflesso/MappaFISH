# MappaFISH

MappaFISH è una mappa interattiva che mostra com'è fatta FISH, la federazione che riunisce in Italia molte associazioni di persone con disabilità. Questa pagina spiega che cos'è il progetto, a cosa serve e che cosa si trova in questa cartella online. Non servono conoscenze su FISH, sulle associazioni o su GitHub.

## Che cos'è FISH

FISH è la Federazione Italiana per i Diritti delle Persone con Disabilità e Famiglie. Prima si chiamava Federazione Italiana per il Superamento dell'Handicap. È nata nel 1994.

Una federazione è un'associazione di associazioni. I suoi soci non sono singole persone, sono organizzazioni. Ognuna resta autonoma e decide da sola, ma tutte insieme parlano con le istituzioni, per esempio con il Governo e con le Regioni, e si fanno sentire di più.

I soci di FISH sono di tre tipi.

- Le associazioni nazionali lavorano in tutta Italia, ciascuna su un gruppo di persone o su un tema. UILDM, per esempio, si occupa di distrofia muscolare. ANFFAS si occupa di disabilità intellettive.
- Le federazioni regionali sono una per regione. Riuniscono le organizzazioni di quel territorio, spesso sezioni locali delle associazioni nazionali.
- Le associazioni benemerite sostengono FISH, ma non votano.

Ogni tanto FISH tiene un Congresso: una grande assemblea in cui le organizzazioni votano gli organi che guidano la federazione. Gli organi sono la Giunta, che decide le linee di lavoro, il Comitato dei garanti, che controlla il rispetto delle regole, e l'organo di controllo, che guarda i conti. L'ultimo Congresso si è tenuto il 27-29 novembre 2026.

## A cosa serve MappaFISH

Lo statuto di FISH dice che ogni organizzazione con diritto di voto conta allo stesso modo. Nella pratica, però, alcune organizzazioni e alcune reti hanno più persone negli organi, più presenza nei territori o più cariche in più posti. MappaFISH serve a vederlo con i dati, cioè a misurare gli equilibri e i rapporti di forza tra le associazioni che compongono le federazioni regionali.

Alcune domande a cui la mappa prova a rispondere:

- Quali associazioni sono presenti in ogni regione?
- Chi siede negli organi di FISH nazionale e delle federazioni regionali?
- Ci sono persone che hanno ruoli in più organizzazioni nello stesso momento?
- Quali gruppi di persone con disabilità hanno voce dentro FISH e quali ne hanno poca?
- Che cosa è cambiato con gli organi eletti nel 2026?

La mappa non dice quanti iscritti ha ogni associazione e non dice chi ha vinto un voto. Non abbiamo questi dati. Misura la presenza nei territori e negli organi, che è una parte del quadro e non tutto.

## Dove trovare la mappa

La mappa non è ancora pubblicata. Il link sarà aggiunto qui quando sarà online.

Link: da aggiungere.

## Che cos'è questa cartella

Questa pagina sta su GitHub, un sito dove si conservano cartelle di file e si tiene traccia di ogni modifica. Una cartella di questo tipo si chiama repository, o più semplicemente repo. Qui dentro non c'è la mappa. Ci sono i dati su cui la mappa si basa e le spiegazioni per capirli.

Non serve avere un account per guardare e scaricare. Si possono leggere i file direttamente dal browser, anche da telefono o da tablet.

### Come aprire e scaricare un file

1. Entra nella cartella che ti interessa, per esempio `data`.
2. Clicca sul nome del file.
3. I file con estensione `.md` si leggono come testo formattato, direttamente nella pagina.
4. I file con estensione `.csv` sono tabelle. GitHub li mostra come tabella, ma non è comodo per lavorarci. Per scaricarli, apri il file e clicca sull'icona di download in alto a destra, poi aprilo con Excel, con Fogli Google o con un programma simile.
5. Per scaricare tutto insieme, clicca sul pulsante verde «Code» nella pagina principale e poi su «Download ZIP».

Un file `.csv` è una tabella scritta come semplice testo, con le colonne separate da virgole. Quasi tutti i programmi per fogli di calcolo lo aprono. Se i caratteri accentati compaiono storti, importa il file scegliendo la codifica UTF-8.

## Che cosa c'è nella cartella

La cartella ha quattro parti: `data`, `docs`, `Associate` e `scripts`.

### `data`: le tabelle

È la parte più utile. Contiene i dati raccolti e ordinati, pronti da usare.

| File | Che cosa contiene |
|---|---|
| `enti.csv` | L'elenco di tutte le organizzazioni: 58 righe, una per organizzazione. Per ognuna ci sono il nome, il tipo (nazionale, benemerita, regionale), le etichette sul tipo di disabilità che rappresenta, la categoria primaria, se si occupa di malattie rare o croniche, e la scadenza dei suoi organi. |
| `cariche.csv` | L'elenco delle cariche: più di 700 righe, una per ogni persona in ogni ruolo. Dice chi è presidente, vicepresidente, consigliere o garante, di quale organizzazione e di quale organo, e se il ruolo è in corso oppure passato. |
| `persone.csv` | L'elenco delle persone: quasi 600 righe, una per persona. Per ognuna dice in quante organizzazioni ha un ruolo adesso. Serve a trovare chi ha più incarichi. |
| `federate_regionali.csv` | L'elenco delle 285 organizzazioni che fanno parte delle federazioni regionali, con la regione. Se nel testo originale si capisce a quale rete nazionale appartengono, è scritto. Altrimenti il campo resta vuoto. |
| `cariche_nazionali_grezze.csv` | Un file di passaggio, prodotto dal programma che legge le schede. Serve a chi vuole rifare il lavoro. Per usare i dati, meglio guardare `cariche.csv`. |
| `README.md` | La spiegazione tecnica delle colonne e dei limiti dei dati, per chi lavora sulle tabelle. |
| `controllo.md` | Il registro dei dubbi e delle decisioni: quali nomi uguali sono stati trattati come la stessa persona, quali dati mancano, che cosa è stato verificato e quando. |

Le tabelle si collegano tra loro con gli id, brevi sigle che identificano ogni organizzazione e ogni persona. Per esempio `UILDM` è l'id dell'associazione UILDM. Se si cerca lo stesso id in `enti.csv` e in `cariche.csv`, si trovano l'organizzazione e le sue cariche.

### `docs`: i documenti di spiegazione

| File | Che cosa contiene |
|---|---|
| `guida-etichette.md` | La guida alle etichette e alle categorie sulla disabilità, scritta per chi parte da zero. Spiega che cosa significa ogni etichetta, come è stata scelta e come si legge la sezione della mappa che le usa. Se hai dubbi su una categoria, comincia da qui. |
| `Statuto-FISH.pdf` | Lo statuto di FISH, cioè le regole con cui funziona la federazione. Spiega chi vota, quanti delegati ha ogni organizzazione e come sono fatti gli organi. |

### `Associate`: gli appunti originali

Sono le schede che abbiamo scritto leggendo il sito di FISH e i siti delle singole associazioni, nell'estate del 2026, con alcuni aggiornamenti a novembre. Ogni scheda è un file di testo con i dati di una organizzazione: che cosa fa, chi la guida, quando scadono gli organi. Da queste schede nascono le tabelle di `data`.

- `Associazioni nazionali`: una scheda per ognuna delle associazioni nazionali.
- `Associazioni benemerite`: una scheda per ognuna delle benemerite.
- `Federazioni regionali`: una scheda per ognuna delle federazioni regionali, con il suo elenco di organizzazioni federate.
- `FISH ETS.md`: la scheda di FISH nazionale, con i suoi organi.
- `Chi fa parte di FISH.md`: le differenze tra i tre tipi di soci secondo lo statuto.

Se vuoi verificare da dove viene un dato, cerca la scheda corrispondente. Nella tabella `cariche.csv` la colonna `fonte` dice qual è.

### `scripts`: i programmi

Sono piccoli programmi in Python che leggono le schede di `Associate` e producono le tabelle di `data`. Servono solo a chi vuole rigenerare i dati da zero. Per usare le tabelle non servono. Una parte dei dati più recenti, per esempio gli organi eletti nel 2026, è stata inserita a mano e questi programmi non la producono ancora.

## Che cosa puoi farci

- Leggere le schede per capire come è fatta una associazione.
- Scaricare le tabelle e contare, filtrare o ordinare con Excel o Fogli Google. Per esempio, filtrare `cariche.csv` per un'organizzazione e vedere chi la guida.
- Cercare una persona in `persone.csv` e vedere in quante organizzazioni ha un ruolo.
- Controllare un dato che ti sembra sbagliato risalendo alla scheda da cui viene.
- Citare i dati in un articolo, in una tesi o in un documento, indicando la fonte e la data in cui li hai scaricati.

## Che cosa tenere presente

- I dati sono una bozza da rivedere. Le etichette sul tipo di disabilità e le categorie sono scelte di chi cura il progetto, non delle associazioni.
- Due persone con lo stesso nome sono trattate come la stessa persona finché nessuno controlla. Può capitare che siano omonime.
- Alcune federazioni regionali non hanno aggiornato i loro organi sul sito. I dati sono quelli pubblicati al 29 novembre 2026 e `controllo.md` elenca quali sono scaduti.
- Un campo vuoto non vuol dire che qualcosa non esiste. Spesso vuol dire solo che la fonte non lo dice.
- Gli organi di FISH nazionale eletti nel 2026 vengono da una comunicazione ricevuta il 2 dicembre 2026. Quella comunicazione non indica i ruoli, a parte quello del presidente. I quattro membri supplenti compaiono come membri ordinari.

## Segnalare un errore

Se trovi un dato sbagliato o mancante, puoi scrivere a chi cura il progetto, Simone Riflesso, all'indirizzo [simoneriflesso@gmail.com](mailto:simoneriflesso@gmail.com). Indica il file, la riga e che cosa non torna. Chi ha un account GitHub può anche aprire una segnalazione dalla scheda «Issues» di questa pagina.

## Data e versione

Dati aggiornati a dicembre 2026. Raccolta iniziale a luglio 2026, aggiornamenti il 29 novembre e il 2 dicembre.
