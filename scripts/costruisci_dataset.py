"""Costruisce i dataset in data/ a partire da Associate/ (dati raccolti a luglio 2026).
Uso, dalla radice della repo:
  python3 -I scripts/estrai_nazionali.py && python3 -I scripts/costruisci_dataset.py"""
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
 ("APICI","APICI Associazioni Provinciali Invalidi Civili e Cittadini Anziani"),("ASITOI","AS.IT.O.I Associazione Italiana Osteogenesi Imperfetta"),("ASBI","Associazione Spina Bifida Italia ODV"),
 ("XFRAGILE","Associazione Italiana Sindrome X Fragile"),("DPI","DPI Disabled Peoples' International Italia"),("ENIL","ENIL Italia"),
 ("FAIP","FAIP Federazione delle Associazioni Italiane di Persone con Lesione al Midollo Spinale"),("FAIS","FAIS Federazione delle Associazioni Incontinenti e Stomizzati"),
 ("FIADDA","FIADDA APS Federazione Italiana per i Diritti delle Persone Sorde e Famiglie"),("SMA","Famiglie SMA APS ETS"),("FNATC","FNATC Federazione Nazionale Associazioni Trauma Cranico"),
 ("GLI_AMICI_DI_LUCA","Gli Amici di Luca"),("ASPERGER","Gruppo Asperger Onlus"),("LEGA_FILO_ORO","Lega del Filo d'Oro"),("LIFC","LIFC Lega Italiana Fibrosi Cistica"),
 ("MAC","MAC Movimento Apostolico Ciechi"),("OMAR","O.MA.R. Osservatorio Malattie Rare"),("PARENT","Parent Project Onlus"),("PARKINSON","Parkinson Italia"),
 ("RETINA","Retina Italia Onlus Associazione Nazionale per la Lotta alle Distrofie Retiniche"),("SPECIAL","Special Olympics Italia"),("UILDM","UILDM Unione Italiana Lotta alla Distrofia Muscolare"),
 ("UNITALSI","UNITALSI Unione Nazionale Italiana Trasporto Ammalati a Lourdes e Santuari Internazionali")]
BEN = [("AIRETT","AIRETT – Associazione Italiana Sindrome di Rett"),("ANFAMIV","ANFAMIV – Associazione Nazionale delle Famiglie dei Minorati Visivi"),
 ("APRI","APRI – Associazione per la ricerca sull’autismo Cimadori"),("MARINO","Fondazione Marino per l’Autismo ETS"),("LEGA_ARCOBALENO","Lega Arcobaleno contro le Barriere"),
 ("MOVI","MOVI – Movimento di Volontariato Italiano"),("TAI","TAI – Associazione Thalidomidici Italiani"),("UFHA","UFHA – Unione Famiglie Persone con disabilità"),
 ("LNDLH","LNDLH – Lega nazionale diritto al lavoro dei portatori di handicap")]

# etichette PROVVISORIE (ipotesi di Claude dalle descrizioni nei file; da rivedere)
# disabilita: elenco multiplo | asse: persone / famiglie / misto / servizi / divulgazione / sport / volontariato_religioso | servizi: gestisce servizi? (si/no/?)
ET = {
"ABC":(["disabilita_grave_gravissima","fisica_motoria"],"famiglie","?"),"ADV":(["sensoriale_visiva"],"persone","?"),
"AICE":(["neurologica","malattia_cronica"],"misto","?"),"AIPD":(["intellettiva_neurosviluppo","genetica"],"misto","?"),
"AISA":(["neurologica","malattie_rare"],"misto","?"),"AISM":(["neurologica","malattia_cronica"],"persone","si"),
"AISTOM":(["malattia_cronica","fisica_motoria"],"persone","?"),"ANFFAS":(["intellettiva_neurosviluppo"],"famiglie","si"),
"ANGSA":(["autismo","intellettiva_neurosviluppo"],"famiglie","?"),"ANIEP":(["trasversale","fisica_motoria"],"persone","?"),
"APICI":(["trasversale","fisica_motoria"],"servizi","si"),"ASITOI":(["malattie_rare","fisica_motoria"],"misto","?"),
"ASBI":(["fisica_motoria","neurologica","malattie_rare"],"misto","?"),"XFRAGILE":(["intellettiva_neurosviluppo","genetica","malattie_rare"],"famiglie","?"),
"DPI":(["trasversale"],"vita_indipendente","?"),"ENIL":(["trasversale"],"vita_indipendente","no"),"FAIP":(["lesione_midollare","fisica_motoria"],"persone","?"),
"FAIS":(["malattia_cronica","fisica_motoria"],"persone","?"),"FIADDA":(["sensoriale_uditiva"],"famiglie","?"),
"SMA":(["neuromuscolare","malattie_rare"],"misto","?"),"FNATC":(["cerebrolesione_acquisita"],"misto","?"),
"GLI_AMICI_DI_LUCA":(["cerebrolesione_acquisita"],"servizi","si"),"ASPERGER":(["autismo"],"famiglie","?"),
"LEGA_FILO_ORO":(["sensoriale_sordocecita","disabilita_grave_gravissima"],"servizi","si"),"LIFC":(["malattia_cronica","malattie_rare"],"misto","?"),
"MAC":(["sensoriale_visiva"],"volontariato_religioso","?"),"OMAR":(["malattie_rare"],"divulgazione","no"),
"PARENT":(["neuromuscolare","malattie_rare"],"misto","?"),"PARKINSON":(["neurologica","malattia_cronica"],"misto","?"),
"RETINA":(["sensoriale_visiva","malattie_rare"],"persone","?"),"SPECIAL":(["intellettiva_neurosviluppo"],"sport","si"),
"UILDM":(["neuromuscolare"],"misto","si"),"UNITALSI":(["trasversale"],"volontariato","si"),
"AIRETT":(["intellettiva_neurosviluppo","genetica","malattie_rare"],"famiglie","?"),"ANFAMIV":(["sensoriale_visiva"],"famiglie","si"),
"APRI":(["autismo","intellettiva_neurosviluppo"],"misto","?"),"MARINO":(["autismo"],"servizi","si"),
"LEGA_ARCOBALENO":(["trasversale"],"?","?"),"MOVI":(["trasversale"],"volontariato","?"),
"TAI":(["fisica_motoria"],"persone","?"),"UFHA":(["disabilita_grave_gravissima","trasversale"],"famiglie","?"),"LNDLH":(["trasversale"],"?","?"),
}
# scadenze/aggiornamento organi nazionali, dai file (testo libero)
SCAD = {"XFRAGILE":"consiglio 2023-2026 (scade nel 2026)","AIPD":"2025 (scaduta; sito non funzionante al 2026-11-29, non verificabile)","AISM":"consiglio 2026-2029 (aggiornato 2026-11-29)","ANIEP":"2025-2027","MAC":"2025-2029","AIRETT":"eletto 2023",
 "ANFAMIV":"in carica da ottobre 2023","FIADDA":"in carica da novembre 2024","FAIP":"consiglio 2026-2030 (aggiornato 2026-11-29)","FAIS":"","SMA":""}

enti=[]
for i,n in NAZ: enti.append(dict(id=i,nome=n,tipo="nazionale",regione="",file=find("Associazioni nazionali",n)))
for i,n in BEN: enti.append(dict(id=i,nome=n,tipo="benemerita",regione="",file=find("Associazioni benemerite",n)))
for i,v in DR.R.items(): enti.append(dict(id="FISH_"+i,nome=v["nome"],tipo="regionale",regione=i.replace("_"," ").title(),file=find("Federazioni regionali",v["file"][:-3])))
E={e["id"]:e for e in enti}
for e in enti:
    et=ET.get(e["id"])
    lab=list(et[0]) if et else []
    if ("neuromuscolare" in lab or "neurologica" in lab) and "fisica_motoria" not in lab: lab.append("fisica_motoria")
    e["malattia_rara"]="si" if "malattie_rare" in lab else ("no" if lab else "")
    e["condizione_cronica"]="si" if "malattia_cronica" in lab else ("no" if lab else "")
    lab=[x for x in lab if x not in ("malattie_rare","malattia_cronica")]
    e["etichette_disabilita"]=";".join(lab)
    e["asse_rappresentanza"]=et[1] if et else ""
    e["gestisce_servizi"]=et[2] if et else ""
    e["classificazione"]="ipotesi_da_rivedere" if et else ""
    e["scadenza_organi"]=SCAD.get(e["id"],"") if e["tipo"]!="regionale" else DR.R[e["id"][5:]]["scadenza"]
    e["file"]=e["file"].replace("\\","/")
    e["data_raccolta"]="2026-07"

# ---------- FISH nazionale (organi 2022-2026, da Associate/FISH ETS.md) ----------
FN=[("Vincenzo Falabella","Presidente","FAIP","direttivo"),("Roberto Speziale","Vicepresidente vicario","ANFFAS","direttivo"),("Mario Alberto Battaglia","Vicepresidente","AISM","direttivo"),
("Annunziata Coppedè","Vicepresidente","FISH Calabria","direttivo"),("Antonio Cotura","Tesoriere","FIADDA","direttivo"),("Maria Cristina Dieci","Segretario","FISH Emilia-Romagna","direttivo"),
("Daniele Romano","Membro di giunta","FISH Campania","direttivo"),("Maria Rosaria Duraccio","Membro di giunta","ENIL e DPI","direttivo"),("Stefania Leone","Membro di giunta","ADV","direttivo"),
("Michele Adamo","Membro di giunta","UILDM","direttivo"),("Marco Espa","Membro di giunta","ABC","direttivo"),("Giovanni Marino","Membro di giunta","ANGSA","direttivo"),("Alessandro Manfredi","Membro di giunta","FISH Lombardia","direttivo")]
FN_G=[("Salvatore Nocera"),("Donata Pagetti Vivanti"),("Giampiero Licinio"),("Silvia Cutrera"),("Paolo Fogar")]
FN_R=[("Franco Giona"),("Fabio Lacalamita"),("Augusto Eugeni"),("Assia Andrao"),("Guido Trinchieri")]
enti.append(dict(id="FISH_NAZIONALE",nome="FISH ETS (nazionale)",tipo="fish_nazionale",regione="",file="Associate/FISH ETS.md",etichette_disabilita="",malattia_rara="",condizione_cronica="",asse_rappresentanza="",gestisce_servizi="",classificazione="",scadenza_organi="2022-2026 (Congresso 27-29 novembre 2026)",data_raccolta="2026-11"))
E["FISH_NAZIONALE"]=enti[-1]
FF="Associate/FISH ETS.md"; SC="2022-2026"
os.makedirs("data",exist_ok=True)
def w(path,fields,rows):
    with open(path,"w",newline="",encoding="utf-8") as f:
        wr=csv.DictWriter(f,fieldnames=fields); wr.writeheader(); wr.writerows(rows)
w("data/enti.csv",["id","nome","tipo","regione","etichette_disabilita","malattia_rara","condizione_cronica","asse_rappresentanza","gestisce_servizi","classificazione","scadenza_organi","data_raccolta","file"],enti)

# ---------- cariche ----------
ALIAS = {"giuseppe definis":"giuseppe de finis","andriano favaretto":"adriano favaretto","nunzia coppede":"annunziata coppede"}
righe=[]
for r in csv.DictReader(open("data/cariche_nazionali_grezze.csv",encoding="utf-8")):
    righe.append(dict(ente=r["associazione"],organo=r["organo"],livello=r["livello"],nome=r["nome"],ruolo=r["ruolo"],area=r["area"],affiliazione=r["associazione_origine"],stato=r["stato"],fonte=r["file"],scadenza=SCAD.get(r["associazione"],"")))
for i,v in DR.R.items():
    for stato,lista,scad in (("attuale",v["attuale"],v["scadenza"]),("passato",v["passato"],v["scadenza_passata"])):
        for nome,ruolo,orig in lista:
            organo="Organi regionali"
            righe.append(dict(ente="FISH_"+i,organo=organo,livello="direttivo",nome=nome,ruolo=ruolo,area=i.replace("_"," ").title(),affiliazione=orig,stato=stato,fonte=E["FISH_"+i]["file"],scadenza=scad))

for n,r,a,l in FN: righe.append(dict(ente="FISH_NAZIONALE",organo="Giunta nazionale",livello=l,nome=n,ruolo=r,area="",affiliazione=a,stato="attuale",fonte=FF,scadenza=SC))
for n in FN_G: righe.append(dict(ente="FISH_NAZIONALE",organo="Comitato dei garanti",livello="garanzia",nome=n,ruolo="Garante",area="",affiliazione="",stato="attuale",fonte=FF,scadenza=SC))
for n in FN_R: righe.append(dict(ente="FISH_NAZIONALE",organo="Collegio dei sindaci revisori",livello="controllo",nome=n,ruolo="Revisore",area="",affiliazione="",stato="attuale",fonte=FF,scadenza=SC))
persone={}
for r in righe:
    k=chiave(r["nome"]); k=ALIAS.get(k,k)
    r["persona_id"]="P"+format(persone.setdefault(k,len(persone)+1),"04d")
w("data/cariche.csv",["persona_id","nome","ente","organo","livello","ruolo","area","affiliazione","stato","scadenza","fonte"],
  [{**{x:r[x] for x in ("nome","ente","organo","livello","ruolo","area","affiliazione","stato","scadenza","fonte")},"persona_id":r["persona_id"]} for r in righe])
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
