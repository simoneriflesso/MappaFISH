# Dataset MappaFISH (bozza per revisione)

Fonte: appunti in `Associate/`, raccolti a luglio 2026 da fishets.it e dai siti delle singole associazioni. Il 29 novembre 2026 sono stati aggiornati FISH Sardegna, FAIP e AISM, e sono stati aggiunti gli organi di FISH Nazionale 2022-2026. Il 29 novembre sera è stata aggiornata anche l'Associazione Italiana Sindrome X Fragile (consiglio direttivo 2023-2026, probiviri, sezioni territoriali). Il 2 dicembre 2026 sono stati caricati gli organi di FISH ETS per il mandato 2026-2031, usciti dal Congresso. Il 7 dicembre sono state riviste le schede di MAC, APRI, Parent Project, LNDLH, TAI, Lega Arcobaleno, FIADDA, Retina Italia e FAIP, e il 13 dicembre i dati di AIPD (da RUNTS). Statuto in `docs/Statuto-FISH.pdf`.

| File | Contenuto |
|---|---|
| `enti.csv` | 58 enti: 33 nazionali, 9 benemerite, 15 federazioni regionali e FISH nazionale. Le etichette di tipo di disabilità (più valori separati da `;`), la `categoria_primaria` (una sola per ente, calcolata dalle etichette) e l'asse di rappresentanza sono **ipotesi da rivedere** (`classificazione`). Le etichette sono state riviste da Simone il 7 dicembre 2026; definizioni in `docs/guida-etichette.md`. `malattia_rara` e `condizione_cronica` sono colonne a parte, non tipi di disabilità |
| `cariche.csv` | 785 cariche (FISH nazionale, nazionali, regionali, presidenti di sezione), con `stato` attuale/passato, `livello` direttivo/consiglio/territoriale/garanzia/controllo, fonte |
| `persone.csv` | 612 persone con id univoco. `identita=ipotesi_nome_uguale`: due cariche con lo stesso nome sono trattate come la stessa persona finché non verificato |
| `federate_regionali.csv` | 285 organizzazioni federate nelle regioni. `rete_nazionale_esplicita` compilata solo se sigla o nome compaiono nel testo |
| `MappaFISH_dati.xlsx` | I quattro CSV in un solo foglio di calcolo, uno per scheda. Da rigenerare dopo la revisione di etichette e id del 7 dicembre 2026 |
| `cariche_nazionali_grezze.csv` | output grezzo dello script, intermedio |

Rigenerazione, dalla radice della repo: `python3 -I scripts/estrai_nazionali.py && python3 -I scripts/costruisci_dataset.py && python3 -I scripts/federate.py`

## Limiti noti
- Le federate senza `rete_nazionale_esplicita` (circa due terzi) non sono "indipendenti": semplicemente il file non dice a quale rete appartengono. Non usarle per dire che una rete è assente.
- La presenza di una rete in una regione conta le federate con sigla o nome nel testo. Le sezioni UILDM, AIPD ecc. non citate così sfuggono.
- Nessun dato sui voti né sui partecipanti ai congressi. Qui si misurano presenza territoriale e cariche. Per lo statuto (art. 13) al Congresso ogni organizzazione ha legale rappresentante più tre delegati e si vota per persona; nel Consiglio nazionale (art. 15) c'è una persona per organizzazione. Il diritto è uguale, il peso effettivo al Congresso dipende dai delegati presenti.
- Le benemerite non votano al Congresso, ma compaiono negli organi di alcune federazioni regionali.
- Puglia: federazione commissariata dal 2020-02-16, elenco federate fermo a quella data.
- Organi scaduti e non aggiornati al 2026-11-29: Toscana (2025-04), Valle d'Aosta (2025-02), Liguria (2026-05), Umbria (2026-06). Emilia-Romagna: scadenza non indicata, rinnovo 2025 dedotto dagli appunti. Aggiornati: Sardegna (2031), FAIP (2026-2030), AISM (2026-2029).
- FISH nazionale: gli organi 2026-2031 sono `attuale`, quelli 2022-2026 sono `passato` (organo con suffisso "(precedente)"). Il confronto prima/dopo il Congresso si fa su questi due insiemi.
- Per gli organi 2026-2031 la comunicazione indica solo nomi e, per la presidenza, il ruolo. I ruoli di giunta sono quindi "Membro di giunta", quelli dei garanti "Garante" e dell'organo di controllo "Componente". I quattro supplenti (Fogar e Delogu tra i garanti, Epifani e Leuzzi nell'organo di controllo) sono caricati come membri ordinari, perché il ruolo "supplente" non è stato registrato: nei conteggi pesano come i titolari.
- L'affiliazione dei componenti 2026-2031 non è nella comunicazione: è ripresa dai dati già presenti. Vedi `controllo.md`.
- Le cariche territoriali (presidenti di sezione e simili, 146) hanno `livello=territoriale`. Includendole, le persone con ruoli in più enti attuali sono 46; senza (solo `n_enti_attuali` di `persone.csv`) sono 39.
- AIPD aggiornata il 13 dicembre 2026 con i dati del RUNTS: consiglio eletto il 6 aprile 2025, scadenza stimata 2028. La scheda `AIPD Associazione Italiana Persone Down.md` riporta ancora il consiglio precedente. Le righe di AIPD in `cariche.csv` hanno come fonte il RUNTS.
- Gli id da P0593 a P0612 (20 persone nuove: AIPD, MAC, APRI, Parent Project) sono stati assegnati a mano, in ordine di inserimento. Rigenerando con gli script gli id vengono rinumerati e i dati inseriti a mano si perdono (organi FISH 2026-2031, AIPD, consiglio nazionale MAC, consiglio APRI 2026). Non rigenerare finché gli script non sono aggiornati.
- Il nome del file della scheda di Spina Bifida Italia non contiene più «ODV» (rinominata il 13 dicembre 2026): `fonte` e `file` puntano al nuovo nome.
