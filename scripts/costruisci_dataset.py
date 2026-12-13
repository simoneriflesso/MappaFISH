"""Costruisce i dataset in data/ a partire da Associate/ (dati raccolti a luglio 2026).
Uso, dalla radice della repo:
  python3 -I scripts/estrai_nazionali.py && python3 -I scripts/costruisci_dataset.py
Si ferma senza scrivere se cancellerebbe righe di data/cariche.csv (--forza per procedere)."""
import csv, re, os, glob, unicodedata, sys, collections, json
sys.path.insert(0, os.path.dirname(__file__))
import dati_regionali as DR

def nfc(s): return unicodedata.normalize("NFC", s)
def chiave(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z ]", "", s.replace("'", "").replace("’", "")).strip()
def find(base, stem):
    for f in glob.glob(f"Associate/{base}/*.md"):
        if nfc(os.path.basename(f)[:-3]) == nfc(stem): return f
    return ""

# ---------- enti ----------
NAZ = [  # id, nome esteso, file
 ("ABC","ABC Associazione Bambini Cerebrolesi"),("ADV","ADV Associazione Disabili Visivi"),("AICE","AICE Associazione Italiana Contro l’Epilessia"),
 ("AIPD","AIPD Associazione Italiana Persone Down"),("AISA","AISA Associazione Italiana per la lotta alle Sindromi Atassiche"),("AISM","AISM Associazione Italiana Sclerosi Multipla"),
 ("AISTOM","AISTOM Associazione Italiana Stomizzati"),("ANFFAS","ANFFAS Associazione Nazionale di Famiglie e Persone con Disabilità Intellettive e Disturbi del Neurosviluppo"),
 ("ANGSA","ANGSA Associazione Nazionale Genitori di Soggetti Autistici"),("ANIEP","ANIEP Associazione Nazionale per la promozione e la difesa dei diritti delle persone disabili"),
 ("APICI","APICI Associazioni Provinciali Invalidi Civili e Cittadini Anziani"),("ASITOI","AS.IT.O.I Associazione Italiana Osteogenesi Imperfetta"),("ASBI","Associazione Spina Bifida Italia"),
 ("XFRAGILE","Associazione Italiana Sindrome X Fragile"),("DPI","DPI Disabled Peoples' International Italia"),("ENIL","ENIL Italia"),
 ("FAIP","FAIP Federazione delle Associazioni Italiane di Persone con Lesione al Midollo Spinale"),("FAIS","FAIS Federazione delle Associazioni Incontinenti e Stomizzati"),
 ("FIADDA","FIADDA APS Federazione Italiana per i Diritti delle Persone Sorde e Famiglie"),("SMA","Famiglie SMA APS ETS"),("FNATC","FNATC Federazione Nazionale Associazioni Trauma Cranico"),
 ("GLI_AMICI_DI_LUCA","Gli Amici di Luca"),("GRUPPO_ASPERGER","Gruppo Asperger Onlus"),("LEGA_FILO_DORO","Lega del Filo d'Oro"),("LIFC","LIFC Lega Italiana Fibrosi Cistica"),
 ("MAC","MAC Movimento Apostolico Ciechi"),("OMAR","O.MA.R. Osservatorio Malattie Rare"),("PARENT_PROJECT","Parent Project Onlus"),("PARKINSON","Parkinson Italia"),
 ("RETINA","Retina Italia Onlus Associazione Nazionale per la Lotta alle Distrofie Retiniche"),("SPECIAL_OLYMPICS","Special Olympics Italia"),("UILDM","UILDM Unione Italiana Lotta alla Distrofia Muscolare"),
 ("UNITALSI","UNITALSI Unione Nazionale Italiana Trasporto Ammalati a Lourdes e Santuari Internazionali")]
BEN = [("AIRETT","AIRETT – Associazione Italiana Sindrome di Rett"),("ANFAMIV","ANFAMIV – Associazione Nazionale delle Famiglie dei Minorati Visivi"),
 ("APRI","APRI – Associazione per la ricerca sull’autismo Cimadori"),("FONDAZIONE_MARINO","Fondazione Marino per l’Autismo ETS"),("LEGA_ARCOBALENO","Lega Arcobaleno contro le Barriere"),
 ("MOVI","MOVI – Movimento di Volontariato Italiano"),("TAI","TAI – Associazione Thalidomidici Italiani"),("UFHA","UFHA – Unione Famiglie Persone con disabilità"),
 ("LNDLH","LNDLH – Lega nazionale diritto al lavoro dei portatori di handicap")]

# etichette di tipo, riviste da Simone il 2026-12-07 (restano ipotesi dalle descrizioni nei file; da rivedere).
# La categoria primaria si ricava dalle etichette (vedi categoria_primaria() più sotto).
# disabilita: elenco multiplo | asse: persone / famiglie / misto / servizi / divulgazione / sport / volontariato_religioso | servizi: gestisce servizi? (si/no/?)
ET = {
 "ABC":(["fisica_motoria","cerebrolesione"],"famiglie","?"),
 "ADV":(["sensoriale_visiva"],"persone","?"),
 "AICE":(["fisica_motoria","neurologica","malattia_cronica"],"misto","?"),
 "AIPD":(["intellettiva_neurosviluppo"],"misto","?"),
 "AISA":(["fisica_motoria","neurologica","malattie_rare"],"misto","?"),
 "AISM":(["fisica_motoria","neurologica","malattia_cronica"],"persone","si"),
 "AISTOM":(["fisica_motoria","malattia_cronica"],"persone","?"),
 "ANFFAS":(["intellettiva_neurosviluppo"],"famiglie","si"),
 "ANGSA":(["intellettiva_neurosviluppo","autismo"],"famiglie","?"),
 "ANIEP":(["fisica_motoria","trasversale"],"persone","?"),
 "APICI":(["fisica_motoria","trasversale"],"servizi","si"),
 "ASITOI":(["fisica_motoria","malattie_rare"],"misto","?"),
 "ASBI":(["fisica_motoria","lesione_midollare","malattie_rare"],"misto","?"),
 "XFRAGILE":(["intellettiva_neurosviluppo","malattie_rare"],"famiglie","?"),
 "DPI":(["trasversale"],"vita_indipendente","?"),
 "ENIL":(["trasversale"],"vita_indipendente","no"),
 "FAIP":(["fisica_motoria","lesione_midollare"],"persone","?"),
 "FAIS":(["fisica_motoria","malattia_cronica"],"persone","?"),
 "FIADDA":(["sensoriale_uditiva"],"famiglie","?"),
 "SMA":(["fisica_motoria","neuromuscolare","malattie_rare"],"misto","?"),
 "FNATC":(["fisica_motoria","cerebrolesione"],"misto","?"),
 "GLI_AMICI_DI_LUCA":(["fisica_motoria","cerebrolesione"],"servizi","si"),
 "GRUPPO_ASPERGER":(["intellettiva_neurosviluppo","autismo"],"famiglie","?"),
 "LEGA_FILO_DORO":(["sensoriale_sordocecita"],"servizi","si"),
 "LIFC":(["fisica_motoria","malattie_rare","malattia_cronica"],"misto","?"),
 "MAC":(["sensoriale_visiva"],"volontariato_religioso","?"),
 "OMAR":(["trasversale","malattie_rare"],"divulgazione","no"),
 "PARENT_PROJECT":(["fisica_motoria","neuromuscolare","malattie_rare"],"misto","?"),
 "PARKINSON":(["fisica_motoria","neurologica","malattia_cronica"],"misto","?"),
 "RETINA":(["sensoriale_visiva","malattie_rare"],"persone","?"),
 "SPECIAL_OLYMPICS":(["intellettiva_neurosviluppo"],"sport","si"),
 "UILDM":(["fisica_motoria","neuromuscolare"],"misto","si"),
 "UNITALSI":(["trasversale"],"volontariato","si"),
 "AIRETT":(["intellettiva_neurosviluppo","malattie_rare"],"famiglie","?"),
 "ANFAMIV":(["sensoriale_visiva"],"famiglie","si"),
 "APRI":(["intellettiva_neurosviluppo","autismo"],"misto","?"),
 "FONDAZIONE_MARINO":(["intellettiva_neurosviluppo","autismo"],"servizi","si"),
 "LEGA_ARCOBALENO":(["trasversale"],"?","?"),
 "MOVI":(["trasversale"],"volontariato","?"),
 "TAI":(["fisica_motoria"],"persone","?"),
 "UFHA":(["fisica_motoria","intellettiva_neurosviluppo"],"famiglie","?"),
 "LNDLH":(["trasversale"],"?","?"),
}
# scadenze/aggiornamento organi nazionali, dai file (testo libero)
SCAD = {"XFRAGILE":"consiglio 2023-2026 (scade nel 2026)","AIPD":"2028 (consiglio eletto il 2025-04-06)","APRI":"consiglio aggiornato al 2026","AISM":"consiglio 2026-2029 (aggiornato 2026-11-29)","ANIEP":"2025-2027","MAC":"2025-2029","AIRETT":"eletto 2023",
 "ANFAMIV":"in carica da ottobre 2023","FIADDA":"in carica da novembre 2024","FAIP":"consiglio 2026-2030 (aggiornato 2026-11-29)","FAIS":"","SMA":"","AISA":"2027 (consiglio eletto il 2024-09-27)"}

# scadenza delle cariche passate, dove diversa da quella delle attuali
SCAD_PASSATO = {"AIPD":"sostituiti dal consiglio eletto il 2025-04-06","APRI":"sostituito dal consiglio aggiornato al 2026","PARENT_PROJECT":"non più nella scheda del 2026-12-07"}
# fonte diversa dalla scheda in Associate/
FONTE = {"AIPD":"RUNTS, scheda ente (consultato 2026-12-13)","AISA":"RUNTS, scheda ente (consultato 2026-12-13)"}

NERVOSO = ("neuromuscolare","neurologica","lesione_midollare","cerebrolesione")
def categoria_primaria(lab):
    """Una sola categoria per ente: trasversale se ha l'etichetta trasversale o etichette di più gruppi."""
    fis = "fisica_motoria" in lab or any(x in lab for x in NERVOSO)
    svi = "intellettiva_neurosviluppo" in lab or "autismo" in lab
    sen = any(x.startswith("sensoriale_") for x in lab)
    n = fis + svi + sen
    if "trasversale" in lab or n > 1: return "gruppo_trasversale"
    if n == 0: return "da_classificare"
    return "gruppo_fisica_motoria" if fis else ("gruppo_intellettiva_neurosviluppo" if svi else "gruppo_sensoriale")

enti=[]
for i,n in NAZ: enti.append(dict(id=i,nome=n,tipo="nazionale",regione="",file=find("Associazioni nazionali",n)))
for i,n in BEN: enti.append(dict(id=i,nome=n,tipo="benemerita",regione="",file=find("Associazioni benemerite",n)))
for i,v in DR.R.items(): enti.append(dict(id="FISH_"+i,nome=v["nome"],tipo="regionale",regione=i.replace("_"," ").title(),file=find("Federazioni regionali",v["file"][:-3])))
E={e["id"]:e for e in enti}
for e in enti:
    et=ET.get(e["id"])
    lab=list(et[0]) if et else []
    if any(x in lab for x in NERVOSO) and "fisica_motoria" not in lab: lab.append("fisica_motoria")
    e["malattia_rara"]="si" if "malattie_rare" in lab else ("no" if lab else "")
    e["condizione_cronica"]="si" if "malattia_cronica" in lab else ("no" if lab else "")
    lab=[x for x in lab if x not in ("malattie_rare","malattia_cronica")]
    e["etichette_disabilita"]=";".join(lab)
    e["categoria_primaria"]=categoria_primaria(lab) if et else ""
    e["asse_rappresentanza"]=et[1] if et else ""
    e["gestisce_servizi"]=et[2] if et else ""
    e["classificazione"]="ipotesi_da_rivedere" if et else ""
    e["scadenza_organi"]=SCAD.get(e["id"],"") if e["tipo"]!="regionale" else DR.R[e["id"][5:]]["scadenza"]
    if e["id"]=="APRI": e["scadenza_organi"]+=" (anno di elezione non indicato)"
    e["file"]=e["file"].replace("\\","/")
    e["data_raccolta"]="2026-07"

# ---------- FISH nazionale (letta da Associate/FISH ETS.md: il mandato più recente è "attuale") ----------
FF="Associate/FISH ETS.md"
ORGANI={"Giunta nazionale":("Giunta nazionale","direttivo","Membro di giunta"),
 "Comitato dei garanti":("Comitato dei garanti","garanzia","Garante"),
 "Organo di controllo":("Organo di controllo","controllo","Componente"),
 "Collegio dei Sindaci Revisori dei conti e organo di controllo":("Collegio dei sindaci revisori","controllo","Revisore")}
AFF={"Retina Italia":"RETINA","Gruppo Asperger":"GRUPPO_ASPERGER","Fish Lombardia":"FISH Lombardia"}
testo=open(FF,encoding="utf-8").read()
blocchi=re.split(r"^## Organi sociali (\d{4}-\d{4})\s*$",testo,flags=re.M)[1:]
mandati=dict(zip(blocchi[::2],blocchi[1::2]))
if not mandati: sys.exit("ERRORE: in FISH ETS.md non trovo «## Organi sociali AAAA-AAAA»")
corrente=max(mandati)
fish=[]
for periodo,blocco in mandati.items():
    attuale=periodo==corrente; organo=None
    for riga in blocco.splitlines():
        riga=riga.replace("\u00ad","").strip()
        m=re.match(r"^\*\*(.+?):\*\*$",riga)
        if m:
            organo=ORGANI.get(m.group(1))
            if not organo: sys.exit("ERRORE: organo FISH non riconosciuto: "+m.group(1))
            continue
        if riga and not riga.startswith("- "): organo=None; continue   # titolo o testo: l'elenco è finito
        if organo and riga.startswith("- "):
            m=re.match(r"^-\s+(.+?)(?:\s*\(([^)]*)\))?(?:\s*–\s*(.+))?$",riga.replace("**","").strip())
            aff=(m.group(2) or "").strip()
            fish.append(dict(ente="FISH_NAZIONALE",organo=organo[0]+("" if attuale else " (precedente)"),livello=organo[1],
              nome=m.group(1).strip(),ruolo=(m.group(3) or organo[2]).strip().capitalize(),area="",affiliazione=AFF.get(aff,aff),
              stato="attuale" if attuale else "passato",fonte=FF,scadenza=periodo))
precedenti=";".join(sorted(p for p in mandati if p!=corrente))
enti.append(dict(id="FISH_NAZIONALE",nome="FISH ETS (nazionale)",tipo="fish_nazionale",regione="",file=FF,etichette_disabilita="",malattia_rara="",condizione_cronica="",asse_rappresentanza="",gestisce_servizi="",classificazione="",scadenza_organi=f"{corrente} (organi eletti dal Congresso 27-29 novembre 2026; precedenti {precedenti})",data_raccolta="2026-12"))
E["FISH_NAZIONALE"]=enti[-1]
os.makedirs("data",exist_ok=True)
def w(path,fields,rows):
    with open(path,"w",newline="",encoding="utf-8") as f:
        wr=csv.DictWriter(f,fieldnames=fields); wr.writeheader(); wr.writerows(rows)
# ---------- cariche ----------
ALIAS = {"giuseppe definis":"giuseppe de finis","andriano favaretto":"adriano favaretto","nunzia coppede":"annunziata coppede","maria teresa litani":"maria litani"}
righe=[]
for r in csv.DictReader(open("data/cariche_nazionali_grezze.csv",encoding="utf-8")):
    righe.append(dict(ente=r["associazione"],organo=r["organo"],livello=r["livello"],nome=r["nome"],ruolo=r["ruolo"],area=r["area"],affiliazione=r["associazione_origine"],stato=r["stato"],fonte=FONTE.get(r["associazione"],r["file"]),
        scadenza=(SCAD_PASSATO if r["stato"]=="passato" else {}).get(r["associazione"],SCAD.get(r["associazione"],""))))
for i,v in DR.R.items():
    for stato,lista,scad in (("attuale",v["attuale"],v["scadenza"]),("passato",v["passato"],v["scadenza_passata"])):
        for nome,ruolo,orig in lista:
            organo="Organi regionali"
            righe.append(dict(ente="FISH_"+i,organo=organo,livello="direttivo",nome=nome,ruolo=ruolo,area=i.replace("_"," ").title(),affiliazione=orig,stato=stato,fonte=E["FISH_"+i]["file"],scadenza=scad))

righe+=fish

# id stabili: chi è già in data/cariche.csv mantiene il suo persona_id, i nomi nuovi vanno in coda
CAMPI=("nome","ente","organo","livello","ruolo","area","affiliazione","stato","scadenza","fonte")
vecchie=list(csv.DictReader(open("data/cariche.csv",encoding="utf-8"))) if os.path.exists("data/cariche.csv") else []
def nome_chiave(n): k=chiave(n); return ALIAS.get(k,k)
persone={}
for v in vecchie: persone.setdefault(nome_chiave(v["nome"]),int(v["persona_id"][1:]))
ultimo=max(persone.values(),default=0)
for r in righe:
    k=nome_chiave(r["nome"])
    if k not in persone: ultimo+=1; persone[k]=ultimo
    r["persona_id"]="P"+format(persone[k],"04d")

# non cancellare in silenzio righe che gli script non sanno ricostruire
def firma(r): return tuple(r[x] for x in CAMPI)
perse=collections.Counter(map(firma,vecchie))-collections.Counter(map(firma,righe))
if perse and "--forza" not in sys.argv:
    for p in list(perse)[:30]: print("  -"," | ".join(p[:9]))
    sys.exit(f"ERRORE: {sum(perse.values())} righe di data/cariche.csv andrebbero perse (sopra le prime 30). Nulla è stato scritto. "
             "Riporta la modifica nelle schede in Associate/ oppure, se è voluta, rilancia con --forza.")

# stesso ordine del file esistente, righe nuove in fondo
posti=collections.defaultdict(collections.deque)
for i,v in enumerate(vecchie): posti[firma(v)].append(i)
for r in righe: r["_ordine"]=posti[firma(r)].popleft() if posti[firma(r)] else len(vecchie)
righe.sort(key=lambda r:r["_ordine"])

w("data/enti.csv",["id","nome","tipo","regione","etichette_disabilita","categoria_primaria","malattia_rara","condizione_cronica","asse_rappresentanza","gestisce_servizi","classificazione","scadenza_organi","data_raccolta","file"],enti)
w("data/cariche.csv",["persona_id",*CAMPI],[{x:r[x] for x in ("persona_id",*CAMPI)} for r in righe])
inv={v:k for k,v in persone.items()}
byp=collections.defaultdict(list)
for r in righe: byp[r["persona_id"]].append(r)
pers=[]
for pid,rs in byp.items():
    attuali=[x for x in rs if x["stato"]=="attuale"]
    pers.append(dict(persona_id=pid,nome=rs[0]["nome"],n_enti_attuali=len({x["ente"] for x in attuali if x["livello"]!="territoriale"}),n_enti_totali=len({x["ente"] for x in rs}),
                     enti_attuali=";".join(sorted({x["ente"] for x in attuali})),identita="ipotesi_nome_uguale"))
pers.sort(key=lambda x:(-x["n_enti_attuali"],x["nome"]))
w("data/persone.csv",["persona_id","nome","n_enti_attuali","n_enti_totali","enti_attuali","identita"],pers)
print("enti",len(enti),"cariche",len(righe),"persone",len(pers))
json.dump({"persone":{inv[k]:k for k in inv}},open("/tmp/_x.json","w"))
