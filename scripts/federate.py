"""Estrae le organizzazioni federate dai file regionali e le associa alle reti nazionali.
Mappatura: 'esplicita' se il nome/sigla compare nel testo, altrimenti vuota (nessuna inferenza)."""
import re, glob, os, csv, unicodedata
REG={"Basilicata":"BASILICATA","Calabria":"CALABRIA","Campania":"CAMPANIA","Emilia Romagna":"EMILIA_ROMAGNA","Friuli Venezia Giulia":"FRIULI_VENEZIA_GIULIA","Lazio":"LAZIO","Liguria":"LIGURIA","Lombardia":"LOMBARDIA","Piemonte":"PIEMONTE","Puglia":"PUGLIA","Sardegna":"SARDEGNA","Toscana":"TOSCANA","Umbria":"UMBRIA","Valle d'Aosta":"VALLE_D_AOSTA","Veneto":"VENETO"}
RETI=[("AIPD",r"\bAIPD\b|persone down"),("ANFFAS",r"\bANF+AS+\b|anffas"),("ANGSA",r"\bANGSA\b"),("AISM",r"\bAISM\b|sclerosi multipla"),
("UILDM",r"\bUILDM\b|distrofia muscolare"),("FIADDA",r"\bFIADDA\b"),("AICE",r"\bAICE\b|contro l.epilessia"),("ADV",r"\bADV\b|disabili visivi"),
("ENIL",r"\bENIL\b"),("DPI",r"\bDPI\b"),("FAIP",r"\bFAIP\b"),("ASBI",r"spina bifida|\bASBI\b"),("UNITALSI",r"unitalsi"),("AISA",r"\bAISA\b"),
("SMA",r"famiglie sma"),("PARKINSON",r"parkinson"),("LIFC",r"fibrosi cistica|\bLIFC\b"),("RETINA",r"retina italia"),("FNATC",r"\bFNATC\b"),
("SPECIAL_OLYMPICS",r"special olympics"),("LEGA_FILO_DORO",r"filo d.oro"),("AISTOM",r"\bAISTOM\b"),("FAIS",r"\bFAIS\b"),("ABC",r"\bABC\b.*cerebrolesi|bambini cerebrolesi"),
("MAC",r"movimento apostolico ciechi"),("XFRAGILE",r"x fragile"),("PARENT_PROJECT",r"parent project"),("ASITOI",r"osteogenesi"),
("APRI",r"\bAPRI\b"),("MOVI",r"\bMOVI\b"),("UFHA",r"\bUFHA\b"),("LEGA_ARCOBALENO",r"arcobaleno"),("AIRETT",r"\bAIRETT\b"),("ANFAMIV",r"\bANFAMIV\b")]
def nfc(s): return unicodedata.normalize("NFC",s)
out=[]
for f in sorted(glob.glob("Associate/Federazioni regionali/*.md")):
    nome=nfc(os.path.basename(f)[:-3])
    reg=next((v for k,v in REG.items() if k.lower().replace("'","") in nome.lower().replace("’","").replace("'","")),None)
    if not reg: continue
    sez=None
    for ln in open(f,encoding="utf-8"):
        m=re.match(r"#{2,4}\s+(.*)",ln)
        if m: sez=m.group(1).strip(); continue
        if sez and re.match(r"organizzazioni (federate|promotrici)|associazioni federate|enti federati",sez,re.I) and re.match(r"\s*[-*•]\s+",ln):
            t=re.sub(r"^\s*[-*•]\s+","",ln).strip()
            t=re.sub(r"\[\[([^\]|]+)(\|[^\]]*)?\]\]",r"\1",t); t=re.sub(r"\[([^\]]+)\]\([^)]*\)",r"\1",t); t=re.sub(r"\*\*","",t)
            t=re.sub(r"\s+"," ",t)
            reti=[k for k,p in RETI if re.search(p,t,re.I)]
            out.append(dict(regione=reg,voce=t[:300],sezione=sez,rete_nazionale_esplicita=";".join(reti),
              periodo=("fino al 2020-02-16" if reg=="PUGLIA" else "2026-07"),file=f))
with open("data/federate_regionali.csv","w",newline="",encoding="utf-8") as fo:
    w=csv.DictWriter(fo,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
import collections
c=collections.Counter(o["regione"] for o in out); print(len(out),dict(c))
print("con rete:",sum(1 for o in out if o["rete_nazionale_esplicita"]))
