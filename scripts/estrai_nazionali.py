"""Estrae le cariche delle associazioni nazionali e benemerite dai file MD in Associate/.
Uso: python3 -I scripts/estrai_nazionali.py   (dalla radice della repo)
Scrive data/cariche_nazionali_grezze.csv"""
import re, os, glob, csv, unicodedata

BASE = "Associate"
# file -> (sigla, tipo, [(titolo sezione che contiene i nomi, organo, livello)])
CFG = {
 "ABC": ("ABC","nazionale",[(None,"Consiglio direttivo","direttivo")],"ABC Associazione Bambini Cerebrolesi"),
 "AIPD": ("AIPD","nazionale",[("Consiglio direttivo:","Consiglio direttivo","direttivo"),("Consiglio direttivo precedente","Consiglio direttivo (precedente)","direttivo","passato")],"AIPD Associazione Italiana Persone Down"),
 "AISM": ("AISM","nazionale",[("Consiglio direttivo nazionale 2023 2026 e 2026-2029","Consiglio direttivo nazionale","direttivo")],"AISM Associazione Italiana Sclerosi Multipla"),
 "AISTOM": ("AISTOM","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"AISTOM Associazione Italiana Stomizzati"),
 "ANFFAS": ("ANFFAS","nazionale",[("Giunta esecutiva","Giunta esecutiva","direttivo"),("Consiglio","Consiglio","consiglio")],"ANFFAS Associazione Nazionale di Famiglie e Persone con Disabilità Intellettive e Disturbi del Neurosviluppo"),
 "ANGSA": ("ANGSA","nazionale",[("Consiglio nazionale","Consiglio nazionale","direttivo")],"ANGSA Associazione Nazionale Genitori di Soggetti Autistici"),
 "ANIEP": ("ANIEP","nazionale",[("Consiglio direttivo (2025-2027)","Consiglio direttivo","direttivo")],"ANIEP Associazione Nazionale per la promozione e la difesa dei diritti delle persone disabili"),
 "ASITOI": ("ASITOI","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"AS.IT.O.I Associazione Italiana Osteogenesi Imperfetta"),
 "ASBI": ("ASBI","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"Associazione Spina Bifida Italia"),
 "ENIL": ("ENIL","nazionale",[("Segreteria operativa","Segreteria operativa","direttivo")],"ENIL Italia"),
 "FAIP": ("FAIP","nazionale",[("Consiglio direttivo 2026-2030","Consiglio direttivo","direttivo")],"FAIP Federazione delle Associazioni Italiane di Persone con Lesione al Midollo Spinale"),
 "FAIS": ("FAIS","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"FAIS Federazione delle Associazioni Incontinenti e Stomizzati"),
 "FIADDA": ("FIADDA","nazionale",[("Giunta nazionale","Giunta nazionale","direttivo"),("Consiglio nazionale","Consiglio nazionale","consiglio")],"FIADDA APS Federazione Italiana per i Diritti delle Persone Sorde e Famiglie"),
 "SMA": ("SMA","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo"),("Referenti regionali","Referenti regionali","territoriale")],"Famiglie SMA APS ETS"),
 "FNATC": ("FNATC","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"FNATC Federazione Nazionale Associazioni Trauma Cranico"),
 "GRUPPO_ASPERGER": ("GRUPPO_ASPERGER","nazionale",[("Consiglio Direttivo","Consiglio direttivo","direttivo"),("Referenti regionali","Referenti regionali","territoriale")],"Gruppo Asperger Onlus"),
 "LIFC": ("LIFC","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"LIFC Lega Italiana Fibrosi Cistica"),
 "MAC": ("MAC","nazionale",[("Consiglio di presidenza 2025-2029","Consiglio di presidenza","direttivo"),("Consiglio nazionale 2025-2029","Consiglio nazionale","consiglio")],"MAC Movimento Apostolico Ciechi"),
 "PARENT_PROJECT": ("PARENT_PROJECT","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo"),("Non più nella scheda del 7 dicembre 2026","Consiglio direttivo","direttivo","passato")],"Parent Project Onlus"),
 "PARKINSON": ("PARKINSON","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"Parkinson Italia"),
 "RETINA": ("RETINA","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo"),("Referenti regionali","Referenti regionali","territoriale")],"Retina Italia Onlus Associazione Nazionale per la Lotta alle Distrofie Retiniche"),
 "SPECIAL_OLYMPICS": ("SPECIAL_OLYMPICS","nazionale",[("Consiglio d’amministrazione:","Consiglio d'amministrazione","direttivo"),("Consiglieri:","Consiglieri","direttivo")],"Special Olympics Italia"),
 "UILDM": ("UILDM","nazionale",[("Consiglio direttivo","Consiglio direttivo","direttivo")],"UILDM Unione Italiana Lotta alla Distrofia Muscolare"),
 "UNITALSI": ("UNITALSI","nazionale",[("Consiglio nazionale:","Consiglio nazionale","direttivo")],"UNITALSI Unione Nazionale Italiana Trasporto Ammalati a Lourdes e Santuari Internazionali"),
 "AIRETT": ("AIRETT","benemerita",[("Consiglio direttivo (eletto nel 2023)","Consiglio direttivo","direttivo"),("Referenti regionali","Referenti regionali","territoriale")],"AIRETT – Associazione Italiana Sindrome di Rett"),
 "APRI": ("APRI","benemerita",[("Consiglio direttivo (aggiornato al 2026)","Consiglio direttivo","direttivo"),("Consiglio direttivo precedente","Consiglio direttivo precedente","direttivo","passato")],"APRI – Associazione per la ricerca sull’autismo Cimadori"),
 "UFHA": ("UFHA","benemerita",[("Consiglio direttivo:","Consiglio direttivo","direttivo")],"UFHA – Unione Famiglie Persone con disabilità"),
 "ANFAMIV": ("ANFAMIV","benemerita",[("Organo di amministrazione (in carica da ottobre 2023):","Organo di amministrazione","direttivo")],"ANFAMIV – Associazione Nazionale delle Famiglie dei Minorati Visivi"),
}
def nfc(s): return unicodedata.normalize("NFC", s)
def find(stem):
    for f in glob.glob(BASE+"/*/*.md"):
        if nfc(os.path.basename(f)[:-3]) == nfc(stem): return f
    raise FileNotFoundError(stem)

ROLE_WORDS = r"(presidente|vicepresidente|vice presidente|tesorier[ae]|segretari[oa]|consigliere|consigliera|past presidente|presidente onorario|vicepresidente vicario|responsabile scientifico|membro esterno|garante|amministratore|segretario nazionale|segretaria nazionale|segretario generale|presidente nazionale|vicepresidente nazionale)"
def parse_line(line):
    s = re.sub(r"^\s*(?:[-•*]|\d+[.)])\s*", "", line.strip())
    s = s.replace("**","").strip()
    if not s: return None
    m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*,?\s*(.*)$", s)   # Nome (Ruolo)
    if m and m.group(1):
        nome, ruolo, resto = m.group(1).strip(" -–,"), m.group(2).strip(), m.group(3).strip(" ,")
        return nome, ruolo, resto
    m = re.match(r"^(.*?)\s*[-–,]\s*(.*)$", s)           # Nome - Ruolo / Nome, ruolo
    if m and re.search(ROLE_WORDS, m.group(2), re.I):
        return m.group(1).strip(), m.group(2).strip(), ""
    return s, "", ""

def section_lines(text, titolo):
    lines = text.splitlines()
    if titolo is None:
        return [l for l in lines if re.match(r"^\s*(?:[-•*]|\d+[.)])\s*\S", l)]
    out, on = [], False
    for l in lines:
        t = " ".join(l.strip().lstrip("#").replace("**","").split())
        if not on:
            if t == titolo.strip() and (l.lstrip().startswith("#") or l.strip().endswith(":") or True):
                on = True
            continue
        if l.lstrip().startswith("#"): break
        if re.match(r"^\s*(?:[-•*]|\d+[.)])\s*\S", l): out.append(l)
        elif l.strip().endswith(":") and out: break
        elif l.strip()=="" and out and not re.match(r"^\s*(?:[-•*]|\d+[.)])", l): 
            pass
    return out


ROLE_RE = re.compile(r"(referente|president|vicepresident|vice president|tesorier|segretari|consigliere|consigliera|garante|amministratore|responsabile scientifico|membro|direttore)", re.I)
def post(sigla, tipo, organo, livello, nome, ruolo, note, fonte):
    area = origine = ""
    nome = nome.strip(" *-–")
    if not nome or nome.startswith(("-","*")) or len(nome) > 60: return None
    # "Presidente: Nome"
    m = re.match(r"^(Presidente|Vice Presidente|Vicepresidente|Segretari[oa]|Tesoriere)\s*:\s*(.+)$", nome)
    if m: ruolo, nome = m.group(1), m.group(2)
    # "Nome - Ruolo (Origine)"  (Parkinson Italia)
    m = re.match(r"^(.*?)\s*[-–]\s*(.*)$", nome)
    if m and ROLE_RE.search(m.group(2)) and not ROLE_RE.search(m.group(1)):
        nome, extra = m.group(1).strip(), m.group(2).strip()
        origine = ruolo; ruolo = extra
    # ruolo e note scambiati: (Regione/Origine), Ruolo
    if ruolo and note and not ROLE_RE.search(ruolo) and ROLE_RE.search(note):
        if livello=="direttivo" and "Associazione" in ruolo or "Associazione" in ruolo: origine = ruolo
        else: area = ruolo
        ruolo, note = note, ""
    if livello=="territoriale":
        area = ruolo or area; ruolo = "Referente regionale"
    if ruolo and not ROLE_RE.search(ruolo):
        if "Associazione" in ruolo or "Presidente" in ruolo: origine = origine or ruolo
        else: area = area or ruolo
        ruolo = "Consigliere"
    if note and not area: area = note
    if not ruolo: ruolo = "Membro del Consiglio" if livello=="consiglio" else "Consigliere"
    ruolo = re.sub(r"\?$","",ruolo).strip()
    if sigla=="GRUPPO_ASPERGER" and livello=="direttivo" and "," in ruolo:
        parti=[x.strip() for x in ruolo.split(",")]
        area=parti[-1]; ruolo=parti[0].capitalize()
    nome = nome.replace("Simohe","Simone")
    return [sigla,tipo,organo,livello,nome,ruolo,area,origine,"attuale",fonte]

rows=[]
for key,(sigla,tipo,sections,stem) in CFG.items():
    path = find(stem)
    text = open(path,encoding="utf-8").read()
    for titolo,organo,livello,*stato in sections:
        lines = section_lines(text, titolo)
        if not lines: raise SystemExit(f"ERRORE: in {path} non trovo la sezione «{titolo}» (titolo cambiato?)")
        for l in lines:
            r = parse_line(l)
            if not r: continue
            x = post(sigla,tipo,organo,livello,*r,os.path.relpath(path))
            if x:
                if stato: x[8] = stato[0]
                if sigla=="APRI": x[5] = x[5][:1].upper()+x[5][1:]
                rows.append(x)

# --- sezioni extra con regex dedicate ---
def read(stem): 
    p=find(stem); return open(p,encoding="utf-8").read(), os.path.relpath(p)
# UILDM: presidenti di sezione
t,fp = read(CFG["UILDM"][3])
for m in re.finditer(r"^\d+\.\s+UILDM ([^(–]+?)(?:\s*\(([^)]*)\))?\s*–\s*Presidente:\s*(.+)$", t, re.M):
    sede, loc, pres = m.group(1).strip(), m.group(2) or "", m.group(3).strip()
    reg = loc.split(",")[-1].strip()
    rows.append(["UILDM","nazionale","Presidenti di sezione","territoriale",pres,"Presidente di sezione",reg,"UILDM "+sede,"attuale",fp])
# FAIP: presidenti delle associazioni aderenti
t,fp = read(CFG["FAIP"][3])
sec = t.split("### Associazioni regionali (15)")[1].split("Queste associazioni")[0]
for m in re.finditer(r"^\d+\.\s+(.+?)\s+\(([^)]*)\)\s+[–-]\s+([^\n*(]+?)\s*(?:\(|$)", sec, re.M):
    rows.append(["FAIP","nazionale","Presidenti associazioni aderenti","territoriale",m.group(3).strip(),"Presidente dell'associazione aderente",m.group(2),m.group(1).strip(),"attuale",fp])
# Gruppo Asperger: presidenti delle associazioni regionali
t,fp = read(CFG["GRUPPO_ASPERGER"][3])
sec = t.split("### Associazioni regionali")[1].split("### Referenti")[0]
for m in re.finditer(r"^\d+\.\s+(.+?)\s+\(([^)]*)\)\s+—\s+(.+)$", sec, re.M):
    rows.append(["GRUPPO_ASPERGER","nazionale","Presidenti associazioni regionali","territoriale",m.group(3).strip(),"Presidente dell'associazione regionale",m.group(2),m.group(1).strip(),"attuale",fp])
# FAIP: consiglio direttivo passato
t,fp = read(CFG["FAIP"][3])
sec = t.split("### Consiglio direttivo passato")[1].split("(rinnovo")[0]
for l in sec.splitlines():
    m = re.match(r"^\s*-\s*(.+?)\s*\(([^)]*)\)\s*,?\s*(.*)$", l)
    if m: rows.append(["FAIP","nazionale","Consiglio direttivo (precedente)","direttivo",m.group(1).strip(),m.group(3).strip() or "Consigliere","",m.group(2),"passato",fp])
# AISM: rilevazione precedente (past)
t,fp = read(CFG["AISM"][3])
sec = t.split("Scorsa rilevazione:")[1].split("Scadenza")[0]
for l in sec.splitlines():
    m = re.match(r"^\s*-\s*(.+?)\s*\(([^)]*)\),\s*(.+)$", l)
    if m: rows.append(["AISM","nazionale","Giunta (rilevazione precedente)","direttivo",m.group(1).strip(),m.group(3).strip(),m.group(2),"","passato",fp])
# X Fragile: consiglio direttivo 2023-2026, probiviri, sezioni territoriali
t,fp = read("Associazione Italiana Sindrome X Fragile")
def blocco(inizio, fine):
    return t.split(inizio)[1].split(fine)[0]
for l in blocco("## Consiglio direttivo 2023-2026","Collegio dei Probiviri").splitlines():
    m = re.match(r"^\s*-\s*(.+?)\s*\(([^)]*)\)\s*-\s*(.+)$", l)
    if m: rows.append(["XFRAGILE","nazionale","Consiglio direttivo","direttivo",m.group(1).strip(),m.group(2).strip(),m.group(3).strip(),"","attuale",fp])
for l in blocco("Collegio dei Probiviri","## Sezioni territoriali").splitlines():
    m = re.match(r"^\s*-\s*(.+?)\s*$", l)
    if m: rows.append(["XFRAGILE","nazionale","Collegio dei probiviri","garanzia",m.group(1).strip(),"Probiviro","","","attuale",fp])
for l in blocco("## Sezioni territoriali","Fonte").splitlines():
    m = re.match(r"^\s*-\s*(.+?)\s*\(([^)]*)\)\s*$", l)
    if m: rows.append(["XFRAGILE","nazionale","Sezioni territoriali","territoriale",m.group(1).strip(),"Referente di sezione",m.group(2).strip(),"X Fragile "+m.group(2).strip(),"attuale",fp])
# AISA: consiglio direttivo, righe "- Nome (Ruolo) – Sezione"
t,fp = read("AISA Associazione Italiana per la lotta alle Sindromi Atassiche")
consiglio = re.findall(r"^-\s+(.+?)\s+\((Presidente|Vicepresidente|Consigliere|Consigliera)\)\s+–\s+(.+?)\s*$", t.split("## Consiglio direttivo")[1].split("\n## ")[0], re.M)
if not consiglio: raise SystemExit(f"ERRORE: in {fp} non trovo il consiglio direttivo (formato cambiato?)")
for nome,ruolo,sez in consiglio:
    rows.append(["AISA","nazionale","Consiglio direttivo","direttivo",nome,ruolo,"",sez,"attuale",fp])
# Presidenti citati fuori dalle liste (campo "Presidente::" o "Presidente:")
PRES = {"ADV":"ADV Associazione Disabili Visivi","AICE":"AICE Associazione Italiana Contro l’Epilessia",
 "GLI_AMICI_DI_LUCA":"Gli Amici di Luca","DPI":"DPI Disabled Peoples' International Italia","APICI":"APICI Associazioni Provinciali Invalidi Civili e Cittadini Anziani",
 "LEGA_FILO_DORO":"Lega del Filo d'Oro","OMAR":"O.MA.R. Osservatorio Malattie Rare","FONDAZIONE_MARINO":"Fondazione Marino per l’Autismo ETS","MOVI":"MOVI – Movimento di Volontariato Italiano"}
for sig,stem in PRES.items():
    t,fp = read(stem)
    m = re.search(r"^\[?\[?Presidente(?: \(direttrice responsabile\))?:*\]?\]?:?\s*\[*([^\]\n]+?)\]*\s*$", t, re.M)
    if m:
        nome=m.group(1).strip()
        nome=re.sub(r"^\[\[|\]\]$","",nome)
        rows.append([sig,"nazionale" if sig not in("FONDAZIONE_MARINO","MOVI") else "benemerita","Presidenza","direttivo",nome,"Presidente","","","attuale",fp])
rows.append(["TAI","benemerita","Presidenza","direttivo","Vincenzo Tomasso","Presidente","","","attuale","Associate/Associazioni benemerite/TAI – Associazione Thalidomidici Italiani.md"])
rows.append(["LNDLH","benemerita","Presidenza","direttivo","Vincenza Zagaria","Presidente","","","attuale",os.path.relpath(find("LNDLH – Lega nazionale diritto al lavoro dei portatori di handicap"))])
rows.sort(key=lambda r:(r[0],r[3],r[2]))
with open("data/cariche_nazionali_grezze.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["associazione","tipo","organo","livello","nome","ruolo","area","associazione_origine","stato","file"]); w.writerows(rows)
print(len(rows),"righe")
