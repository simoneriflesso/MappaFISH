# Dubbi da verificare

## Persone: stesso nome, stessa persona?
- Ettore Focardi compare in ANFFAS e ANGSA.
- Alessandra De Rosa, Angela Martino, Angela Gaetano: AISM e giunta passata FISH Calabria (non unificate nel dataset se i nomi differiscono; se uguali sono unite).
- Due APRI diversi: benemerita di Hanau e APRI Piemonte (omonimi, confermato). Nel dataset `Dajana Gioffrè` ha affiliazione "APRI (Piemonte, omonima della benemerita)". Non fare join su "APRI".
- Giovanni Marino: ANGSA e Fondazione Marino, stessa persona (confermato).

## Varianti di nome
Coppedé/Coppedè (unificate), De Finis/Definis, Adriano/Andriano Favaretto, FVG "Giampiero Licinio" (la fonte ha ordine cognome-nome), ANFFAS con caratteri corrotti.

## Dati assenti
LNDLH ha una scheda dal 7 dicembre 2026 (presidente Vincenza Zagaria, nessun sito). Lega Arcobaleno: nella scheda ci sono le 12 federate e le sedi, nessun nome di organo. TAI: scheda con il solo presidente e la dicitura «Nessun organo direttivo trovato». `Tipo_associazione` manca in molti file.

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

## Organi FISH ETS 2026-2031 (2026-12-02)
- Caricati da una comunicazione ricevuta il 2 dicembre 2026: Giunta (presidente più 12 componenti, 13 in tutto), Comitato dei garanti (5), Organo di controllo (5). Gli organi 2022-2026 passano a `passato` (organo con suffisso "(precedente)"), quindi prima e dopo il Congresso sono entrambi in `cariche.csv`.
- La comunicazione dà un solo ruolo, quello del presidente Falabella. Gli altri sono registrati come "Membro di giunta", "Garante", "Componente". Vicepresidenze, segretario e tesoriere della nuova Giunta non risultano.
- Supplenti: Paolo Fogar ed Ermelinda Delogu (garanti), Antonio Paolo Epifani e Serafino Graziano Leuzzi (organo di controllo). Su indicazione di Simone il ruolo "supplente" non è stato registrato, quindi i quattro compaiono come membri ordinari. Così i garanti e l'organo di controllo risultano da 5 persone ciascuno, mentre i titolari sono 3 per organo. Chi legge i conteggi per organo deve tenerne conto.
- Nomi nuovi, assenti dai dati precedenti: solo Epifani (P0591) e Leuzzi (P0592). Tutti gli altri erano già presenti, con ipotesi "stesso nome = stessa persona".
- Affiliazioni: non sono nella comunicazione, sono riprese dai dati già presenti. Casi da controllare: Maria Cristina Dieci è registrata come ASBI (presidente), ma nel mandato precedente rappresentava FISH Emilia-Romagna; Mario Alberto Battaglia come AISM, Ruggero Mason come Gruppo Asperger, Annunziata Coppedè come FISH Calabria, Giampiero Licinio come FISH Friuli Venezia Giulia, Ermelinda Delogu come FISH Sardegna, Paolo Fogar come FNATC. Franco Giona, Fabio Lacalamita, Antonio Paolo Epifani e Serafino Graziano Leuzzi non hanno affiliazione.
- Chi esce dalla Giunta: Daniele Romano, Maria Rosaria Duraccio, Antonio Cotura, Marco Espa. Mario Alberto Battaglia passa dalla Giunta ai garanti; Assia Andrao passa dai revisori alla Giunta. Escono dai garanti Salvatore Nocera, Donata Pagetti Vivanti e Silvia Cutrera; esce dai revisori Guido Trinchieri. Entrano in Giunta Assia Andrao, Antonio Guarini, Gianluca Pedicini, Giovanni Battista Pesce, Gianfranco Salbini; tra i garanti Ruggero Mason (e Ermelinda Delogu come supplente).
- Le scadenze sono "2026-2031", durata dedotta dal titolo della comunicazione.

## Etichette e categoria primaria (2026-12-07)
- Etichette di tipo (11): fisica_motoria, neuromuscolare, neurologica, lesione_midollare, cerebrolesione, intellettiva_neurosviluppo, autismo, sensoriale_visiva, sensoriale_uditiva, sensoriale_sordocecita, trasversale. Malattia rara e condizione cronica restano due colonne sì/no. Definizioni in linguaggio facile: `docs/guida-etichette.md`.
- Tolte: genetica (ridondante con intellettiva_neurosviluppo e applicata in modo incoerente) e disabilita_grave_gravissima/alto_sostegno (Simone, 7 dicembre). cerebrolesione_acquisita ora si chiama cerebrolesione.
- Scelte di Simone: LIFC in fisica_motoria; O.MA.R. in trasversale; ASBI e FAIP con fisica_motoria e lesione_midollare (ASBI senza neurologica); Gruppo Asperger e Fondazione Marino con intellettiva_neurosviluppo e autismo; UFHA con fisica_motoria e intellettiva_neurosviluppo (non più trasversale); FNATC, Gli Amici di Luca e ABC con cerebrolesione e fisica_motoria; TAI in fisica_motoria.
- Regola: neuromuscolare, neurologica, lesione_midollare e cerebrolesione includono sempre fisica_motoria (`costruisci_dataset.py`).
- Categoria primaria (colonna `categoria_primaria` di `enti.csv`, una sola per ente, solo nazionali e benemerite): gruppo_fisica_motoria (17), gruppo_intellettiva_neurosviluppo (9), gruppo_sensoriale (6), gruppo_trasversale (10). Va in trasversale chi ha l'etichetta trasversale o etichette di più gruppi (oggi UFHA). Il nome "Trasversale" è deciso.
- Id rinominati: ASPERGER in GRUPPO_ASPERGER, LEGA_FILO_ORO in LEGA_FILO_DORO, PARENT in PARENT_PROJECT, SPECIAL in SPECIAL_OLYMPICS, MARINO in FONDAZIONE_MARINO. Aggiornati in tutti i CSV e negli script. Nel mandato 2026-2031 di FISH nazionale l'affiliazione di Ruggero Mason, prima "ASPERGER", ora è "GRUPPO_ASPERGER".
- Da fare: la categoria trasversale riunisce enti diversi (generalisti per i diritti, volontariato e informazione, UFHA). Per distinguerli serve `asse_rappresentanza`. LNDLH e Lega Arcobaleno non hanno una scheda sul contenuto. TAI ne ha una dal 7 dicembre, ma descrive solo gli effetti del talidomide e il presidente.

## Allineamento del 13 dicembre 2026
- Scheda di Spina Bifida Italia rinominata senza «ODV». Aggiornati `nome` e `file` in `enti.csv`, `fonte` in `cariche.csv` e il link nell'elenco delle nazionali. Il nome corrisponde a quello usato in `runts.csv`, dove l'ente risulta APS come nel testo della scheda: la contraddizione tra file (ODV) e testo (APS) è chiusa. Il link dello statuto sul sito di ASBI contiene ancora `version=odv_2026`: da guardare quando si legge lo statuto.
- AIPD: consiglio eletto il 6 aprile 2025 (RUNTS). Escono Anna D'Emilio Puntel e Immacolata Esposito (`passato`), entrano Bruno Arichetta, Federico Dabalà, Carmine D'Angelo e Sara Restante (P0593-P0596). Salbini, Giambarresi, Fatucchi, Grignoli e Meini restano. Non è registrato l'organo di controllo (Angelo Chiocchi in RUNTS). La scheda non è stata ancora riscritta.
- MAC: consiglio di presidenza (3) e consiglio nazionale 2025-2029 (17). Quattordici persone nuove (P0597-P0609). Edda Calligaris, già ANFAMIV e FISH Friuli Venezia Giulia, è trattata come la stessa persona (ipotesi nome uguale): ora ha tre enti attuali.
- APRI: consiglio aggiornato al 2026 di 7 persone. Nuovi Flavio Sartoretto (segretario, P0610) e Anna Torricelli (P0611); Enrico Toffolo, già in ANGSA, diventa vicepresidente. Il vecchio consiglio di 5 persone passa a `passato`. Vilma Cavallazzi non è più nel consiglio. La scheda non indica l'anno di elezione.
- Parent Project: entra Michele Di Silvestro (P0612), Andrea Torre non compare più nella scheda e passa a `passato` (la scheda non dice se è uscito o se manca per dimenticanza).
- LNDLH: `file` e `fonte` ora puntano alla scheda dedicata.
- Non toccate: classificazione ed etichette (ipotesi da rivedere), `asse_rappresentanza` e `gestisce_servizi` (in attesa della decisione sulla sostituzione), FAIP (la scheda dice «19 associazioni», dato vecchio recuperato da Wayback Machine: non usarlo per i conteggi).
- `cariche_nazionali_grezze.csv` è un file di passaggio e non è stato aggiornato.
