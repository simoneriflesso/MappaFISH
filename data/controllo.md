# Dubbi da verificare

## Persone: stesso nome, stessa persona?
- Ettore Focardi compare in ANFFAS e ANGSA.
- Alessandra De Rosa, Angela Martino, Angela Gaetano: AISM e giunta passata FISH Calabria (non unificate nel dataset se i nomi differiscono; se uguali sono unite).
- Due APRI diversi: benemerita di Hanau e APRI Piemonte (omonimi, confermato). Nel dataset `Dajana Gioffrè` ha affiliazione "APRI (Piemonte, omonima della benemerita)". Non fare join su "APRI".
- Giovanni Marino: ANGSA e Fondazione Marino, stessa persona (confermato).

## Varianti di nome
Coppedé/Coppedè (unificate), De Finis/Definis, Adriano/Andriano Favaretto, FVG "Giampiero Licinio" (la fonte ha ordine cognome-nome), ANFFAS con caratteri corrotti.

## Dati assenti
TAI e LNDLH (solo presidente, dall'elenco), Lega Arcobaleno (nessun dato), `Tipo_associazione` mancante in molti file.

## Doppie cariche a livello territoriale
`n_enti_attuali` conta solo direttivo e consiglio. Presidenti di sezione (UILDM, Asperger, FAIP) non rientrano: es. Marcheschi, Tonicello, Zona vanno cercati in `cariche.csv`.

## Etichette
(Superato il 2026-12-07: vedi l'ultima sezione.) Le etichette di disabilità sono mie ipotesi. Da decidere: "trasversale" e "malattia_cronica" sono categorie deboli; O.MA.R., UNITALSI, Special Olympics, Fondazione Marino non sono associazioni di persone con disabilità in senso classico (asse `rappresentanza`).

## Verifiche del 2026-11-29 (a cura di Simone)
- Aggiornati: FISH Sardegna (scadenza giugno 2031), FAIP (consiglio 2026-2030), AISM (consiglio 2026-2029).
- Non aggiornati sul sito FISH: Toscana (nemmeno sul sito regionale), Valle d'Aosta, Liguria, Umbria. Per l'Umbria potrebbero essere state rielette le stesse persone.
- Emilia-Romagna: scadenza non indicata, rinnovo nel 2025 dedotto dagli appunti.
- Puglia: invariata (commissariata). AIPD: sito non funzionante, non verificabile.
- Giampiero Licinio: il cognome è Licinio (confermato).
- FAIP: "Vicepresidente?" per Maria Cristina Dieci ha un punto interrogativo nella fonte.

## Etichette (decisioni di Simone)
Autismo resta separata. Neuromuscolare e neurologica restano distinte ma rientrano anche in fisica e motoria (regola applicata in `costruisci_dataset.py`). ENIL e DPI: asse `vita_indipendente`. UNITALSI e MOVI: asse `volontariato`.
- Malattia rara e condizione cronica sono colonne separate in `enti.csv`, non etichette di disabilità (resta valido; LIFC e O.MA.R. però ora hanno etichette, vedi l'ultima sezione). LIFC (rara e cronica) e O.MA.R. (rara) non hanno altre etichette di disabilità.

## FISH nazionale e statuto (2026-11-29)
- Aggiunti Giunta nazionale (13), Comitato dei garanti (5) e revisori (5), organi 2022-2026, da `Associate/FISH ETS.md`. Il Congresso 27-29 novembre 2026 li rinnova: il "dopo" va caricato a parte.
- Statuto in `docs/Statuto-FISH.pdf`. Art. 13: al Congresso ogni organizzazione (nazionali e regionali) ha legale rappresentante più tre delegati, e si vota per persona; art. 15: il Consiglio nazionale è composto dai presidenti o legali rappresentanti (o delegati) delle nazionali e dai presidenti delle regionali; benemeriti e uditori territoriali partecipano senza voto (solo intervento).
- Quindi il peso al Congresso dipende da quanti delegati manda ogni organizzazione: servono gli elenchi dei partecipanti (2024 e 2026).

## X Fragile (2026-11-29, sera)
- Aggiornati consiglio direttivo 2023-2026 (7), probiviri (3) e 12 referenti di sezione. Il mandato scade nel 2026: da verificare il rinnovo.
- Angela Lepore (referente Campania e consigliera X Fragile) compare anche in FISH Campania; Francesca Marceddu (referente Sardegna) è garante in FISH Sardegna. Stesso nome, trattate come stessa persona.

## Congresso 2026: delegati (2026-11-30)
- Massimo teorico di persone con diritto di voto: 48 organizzazioni (33 nazionali + 15 regionali) x 4 (rappresentante legale + 3 delegati, art. 13) = 192. Riserve: Puglia commissariata (non è chiaro se conserva il voto, 188 senza), quote non in regola (art. 11), delegati effettivi comunicati entro 7 giorni dall'inizio del Congresso (art. 21).
- Quorum in prima convocazione: 50% + 1 = 97 su 192. Modifiche statutarie: due terzi degli aventi titolo = 128.
- Dato dichiarato, NON ufficiale: 102 delegati presenti alla giornata dei dibattiti e delle tavole di lavoro, riferito il 28 novembre 2026 da un membro della Giunta uscente. Non è detto che siano gli aventi diritto di voto, né che coincida con gli accreditati o i votanti al momento degli scrutini, quindi non è confrontabile con il quorum. Verificabile solo con il verbale ufficiale degli scrutini, quando sarà pubblicato.

## Etichette e categoria primaria (2026-12-07)
- Etichette di tipo (11): fisica_motoria, neuromuscolare, neurologica, lesione_midollare, cerebrolesione, intellettiva_neurosviluppo, autismo, sensoriale_visiva, sensoriale_uditiva, sensoriale_sordocecita, trasversale. Malattia rara e condizione cronica restano due colonne sì/no. Definizioni in linguaggio facile: `docs/guida-etichette.md`.
- Tolte: genetica (ridondante con intellettiva_neurosviluppo e applicata in modo incoerente) e disabilita_grave_gravissima/alto_sostegno (Simone, 7 dicembre). cerebrolesione_acquisita ora si chiama cerebrolesione.
- Scelte di Simone: LIFC in fisica_motoria; O.MA.R. in trasversale; ASBI e FAIP con fisica_motoria e lesione_midollare (ASBI senza neurologica); Gruppo Asperger e Fondazione Marino con intellettiva_neurosviluppo e autismo; UFHA con fisica_motoria e intellettiva_neurosviluppo (non più trasversale); FNATC, Gli Amici di Luca e ABC con cerebrolesione e fisica_motoria; TAI in fisica_motoria.
- Regola: neuromuscolare, neurologica, lesione_midollare e cerebrolesione includono sempre fisica_motoria (`costruisci_dataset.py`).
- Categoria primaria (colonna `categoria_primaria` di `enti.csv`, una sola per ente, solo nazionali e benemerite): gruppo_fisica_motoria (17), gruppo_intellettiva_neurosviluppo (9), gruppo_sensoriale (6), gruppo_trasversale (10). Va in trasversale chi ha l'etichetta trasversale o etichette di più gruppi (oggi UFHA). Il nome "Trasversale" è deciso.
- Id rinominati: ASPERGER in GRUPPO_ASPERGER, LEGA_FILO_ORO in LEGA_FILO_DORO, PARENT in PARENT_PROJECT, SPECIAL in SPECIAL_OLYMPICS, MARINO in FONDAZIONE_MARINO. Aggiornati in tutti i CSV e negli script.
- Da fare: la categoria trasversale riunisce enti diversi (generalisti per i diritti, volontariato e informazione, UFHA). Per distinguerli serve `asse_rappresentanza`. LNDLH, Lega Arcobaleno e TAI non hanno una scheda sul contenuto.

