# Dataset MappaFISH (bozza per revisione)

Fonte: appunti in `Associate/`, raccolti a luglio 2026 da fishets.it e dai siti delle singole associazioni. Il 29 novembre 2026 sono stati aggiornati FISH Sardegna, FAIP e AISM, e sono stati aggiunti gli organi di FISH Nazionale 2022-2026. Il 29 novembre sera è stata aggiornata anche l'Associazione Italiana Sindrome X Fragile (consiglio direttivo 2023-2026, probiviri, sezioni territoriali). Statuto in `docs/Statuto-FISH.pdf`.

| File | Contenuto |
|---|---|
| `enti.csv` | 58 enti: 33 nazionali, 9 benemerite, 15 federazioni regionali e FISH nazionale. Le etichette di tipo di disabilità (più valori separati da `;`), la `categoria_primaria` (una sola per ente, calcolata dalle etichette) e l'asse di rappresentanza sono **ipotesi da rivedere** (`classificazione`). Le etichette sono state riviste da Simone il 7 dicembre 2026; definizioni in `docs/guida-etichette.md`. `malattia_rara` e `condizione_cronica` sono colonne a parte, non tipi di disabilità |
| `cariche.csv` | 733 cariche (FISH nazionale, nazionali, regionali, presidenti di sezione), con `stato` attuale/passato, `livello` direttivo/consiglio/territoriale/garanzia/controllo, fonte |
| `persone.csv` | 590 persone con id univoco. `identita=ipotesi_nome_uguale`: due cariche con lo stesso nome sono trattate come la stessa persona finché non verificato |
| `federate_regionali.csv` | 285 organizzazioni federate nelle regioni. `rete_nazionale_esplicita` compilata solo se sigla o nome compaiono nel testo |
| `cariche_nazionali_grezze.csv` | output grezzo dello script, intermedio |

Rigenerazione, dalla radice della repo: `python3 -I scripts/estrai_nazionali.py && python3 -I scripts/costruisci_dataset.py && python3 -I scripts/federate.py`

## Limiti noti
- Le federate senza `rete_nazionale_esplicita` (circa due terzi) non sono "indipendenti": semplicemente il file non dice a quale rete appartengono. Non usarle per dire che una rete è assente.
- La presenza di una rete in una regione conta le federate con sigla o nome nel testo. Le sezioni UILDM, AIPD ecc. non citate così sfuggono.
- Nessun dato sui voti né sui partecipanti ai congressi. Qui si misurano presenza territoriale e cariche. Per lo statuto (art. 13) al Congresso ogni organizzazione ha legale rappresentante più tre delegati e si vota per persona; nel Consiglio nazionale (art. 15) c'è una persona per organizzazione. Il diritto è uguale, il peso effettivo al Congresso dipende dai delegati presenti.
- Le benemerite non votano al Congresso, ma compaiono negli organi di alcune federazioni regionali.
- Puglia: federazione commissariata dal 2020-02-16, elenco federate fermo a quella data.
- Organi scaduti e non aggiornati al 2026-11-29: Toscana (2025-04), Valle d'Aosta (2025-02), Liguria (2026-05), Umbria (2026-06), AIPD (2025, sito non funzionante). Emilia-Romagna: scadenza non indicata, rinnovo 2025 dedotto dagli appunti. Aggiornati: Sardegna (2031), FAIP (2026-2030), AISM (2026-2029).
- Congresso FISH 27-29 novembre 2026: gli organi di FISH nazionale 2022-2026 sono il "prima", il "dopo" non è ancora popolato.
- Le cariche territoriali (presidenti di sezione e simili, 146) hanno `livello=territoriale`. Includendole, le persone con ruoli in più enti attuali sono 43.
