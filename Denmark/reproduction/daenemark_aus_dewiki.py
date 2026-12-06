#!/usr/bin/env python3
"""Liest die historisch belegte dänische Königsfolge aus der deutschen Wikipedia."""
import csv, io, re, urllib.request
from pathlib import Path

import pandas as pd

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'data'
SNAPSHOT=ROOT/'source_snapshot'/'Liste_der_Koenige_Daenemarks.html'
URL='https://de.wikipedia.org/wiki/Liste_der_K%C3%B6nige_D%C3%A4nemarks'
TABLES={'Denmark': list(range(3,12))}

def clean_text(x):
    s=str(x).replace('\xa0',' ').replace('\u2009',' ')
    s=re.sub(r'\[[^]]*\]','',s)
    return re.sub(r'\s+',' ',s).strip()

def choose_col(df,kind):
    cols=list(df.columns)
    names=[' '.join(str(x) for x in c).lower() if isinstance(c,tuple) else str(c).lower() for c in cols]
    if kind=='name':
        for i,s in enumerate(names):
            if 'name' in s or 'herrscher' in s: return cols[i]
        return cols[0]
    for i,s in enumerate(names):
        if kind in s or (kind=='reign' and 'regierungszeit' in s): return cols[i]
    return None

def years(s):
    return [int(x) for x in re.findall(r'(?<!\d)([789]\d\d|1\d{3}|20\d{2})(?!\d)',clean_text(s))]

def first_year(s):
    y=years(s); return y[0] if y else None

def last_year(s):
    y=years(s); return y[-1] if y else None

def fetch_tables(_label):
    if SNAPSHOT.exists():
        raw=SNAPSHOT.read_bytes()
    else:
        req=urllib.request.Request(URL,headers={'User-Agent':'Mozilla/5.0 (Denmark-name-pattern-study/1.0)'})
        raw=urllib.request.urlopen(req,timeout=60).read()
        SNAPSHOT.parent.mkdir(exist_ok=True)
        SNAPSHOT.write_bytes(raw)
    return pd.read_html(io.BytesIO(raw)),URL

def einzelne_namen(name):
    """Zerlegt nur Zellen, die erkennbar mehrere nummerierte Monarchen nennen."""
    if len(re.findall(r'\b[IVXLCDM]+\.',name)) < 2:
        return [name]
    return [x.strip() for x in re.split(r'\s*,\s*|\s+und\s+',name) if x.strip()]

def identitaet(name):
    """Personenschlüssel aus Regnalname und -nummer, ohne Beinamen."""
    m=re.match(r'^(.+?\b[IVXLCDM]+)\.',name)
    return re.sub(r'\s+',' ',m.group(1) if m else name).strip().casefold()

def lesen():
    tabellen,url=fetch_tables('Denmark')
    roh=[]
    for ti in TABLES['Denmark']:
        df=tabellen[ti]; nc=choose_col(df,'name'); rc=choose_col(df,'reign')
        for _,row in df.iterrows():
            name=clean_text(row[nc]); zeit=clean_text(row[rc])
            if not name or name.lower()=='nan' or name.lower()=='interregnum':
                continue
            # Lebensdaten stehen auf der deutschen Seite in derselben Zelle.
            anzeige=re.sub(r'\s*\([^()]*\)\s*$','',name).strip()
            beginn=first_year(zeit)
            ende=None if re.search(r'\bseit\b',zeit,re.I) else last_year(zeit)
            for einzelname in einzelne_namen(anzeige):
                roh.append({'name_wikipedia':einzelname,'regierungszeit':zeit,'beginn':beginn,'ende':ende,'quelltabelle':ti})
    # Nur ein Eintrag je Person, positioniert bei der ersten Königserhebung.
    # Spätere/fortgesetzte Amtszeiten erweitern lediglich die Zeitangabe.
    eintraege=[]; position={}
    for r in roh:
        key=identitaet(r['name_wikipedia'])
        if key not in position:
            position[key]=len(eintraege); eintraege.append(r)
        else:
            alt=eintraege[position[key]]
            alt['beginn']=min(x for x in [alt['beginn'],r['beginn']] if x is not None)
            if alt['ende'] is None or r['ende'] is None: alt['ende']=None
            else: alt['ende']=max(alt['ende'],r['ende'])
            alt['regierungszeit']=f"{alt['beginn']}–{alt['ende']}" if alt['ende'] is not None else f"seit {alt['beginn']}"
            alt['quelltabelle']=f"{alt['quelltabelle']},{r['quelltabelle']}"
    return url,eintraege

def main():
    url,e=lesen(); OUT.mkdir(exist_ok=True)
    with (OUT/'daenemark_dewiki.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=e[0].keys()); w.writeheader(); w.writerows(e)
    print(url)
    for i,r in enumerate(e,1): print(f"{i:02d}. {r['name_wikipedia']} — {r['regierungszeit']}")
    print(f"ANZAHL={len(e)}")

if __name__=='__main__': main()
