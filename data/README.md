# Dataset MappaFISH (bozza per revisione)

Fonte: appunti in `Associate/`, raccolti a luglio 2026 da fishets.it e dai siti delle singole associazioni. Nessun dato è stato verificato online dopo luglio.

| File | Contenuto |
|---|---|
| `enti.csv` | 57 enti: 33 nazionali, 9 benemerite, 15 federazioni regionali. Etichette di disabilità e asse di rappresentanza sono **ipotesi di Claude da rivedere** (`classificazione`) |
| `cariche.csv` | 667 cariche (nazionali, regionali, presidenti di sezione), con `stato` attuale/passato, `livello` direttivo/consiglio/territoriale, fonte |
| `persone.csv` | 564 persone con id univoco. `identita=ipotesi_nome_uguale`: due cariche con lo stesso nome sono trattate come la stessa persona finché non verificato |
| `federate_regionali.csv` | 285 organizzazioni federate nelle regioni. `rete_nazionale_esplicita` compilata solo se sigla o nome compaiono nel testo |
| `cariche_nazionali_grezze.csv` | output grezzo dello script, intermedio |

Rigenerazione: `python3 -I scripts/estrai_nazionali.py && python3 -I scripts/costruisci_dataset.py && python3 -I scripts/federate.py`

## Limiti noti
- Le federate senza `rete_nazionale_esplicita` (circa due terzi) non sono "indipendenti": semplicemente il file non dice a quale rete appartengono. Non usarle per dire che una rete è assente.
- La presenza di una rete in una regione conta le federate con sigla o nome nel testo. Le sezioni UILDM, AIPD ecc. non citate così sfuggono.
- Il peso formale in FISH è uguale per tutti (nessun dato sui voti). Qui si misurano presenza territoriale e cariche.
- Le benemerite non votano al Congresso, ma compaiono negli organi di alcune federazioni regionali.
- Puglia: federazione commissariata dal 2020-02-16, elenco federate fermo a quella data.
- Organi scaduti o in rinnovo: Toscana (2025-04), Valle d'Aosta (2025-02), AIPD (2025), Liguria, Umbria, Sardegna, FAIP (2026), AISM. Congresso FISH 27-29 novembre 2026: il "dopo" non è ancora popolato.
