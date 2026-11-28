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
Le etichette di disabilità sono mie ipotesi. Da decidere: "trasversale" e "malattia_cronica" sono categorie deboli; O.MA.R., UNITALSI, Special Olympics, Fondazione Marino non sono associazioni di persone con disabilità in senso classico (asse `rappresentanza`).
