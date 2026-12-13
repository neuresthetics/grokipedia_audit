#!/usr/bin/env python3
"""Evidence retrieval for the full pass 2 re-read (2026-12-12).
For each cited sentence: (1) key tokens (years, numbers, capitalised names, quoted phrases)
are looked up in the union of its cited sources' text; (2) the best-matching windows of each
cited source are pulled by content-word overlap. Output is a reading aid only: every verdict
was then set by reading the sentence and these excerpts (and the source file where needed).
Usage: evidence_full.py CACHE_DIR OUT_JSONL"""
import csv, re, sys, os, json, unicodedata
cache, out = sys.argv[1], sys.argv[2]
STOP=set("the a an of and or to in on for with by as at from that this which who whom whose is are was were be been being it its his her their he she they them not no but also into than then such these those through between within about over under upon after before while during can could would should may might must will shall has have had do does did only both all any each other more most some many much very one two three first second new one's".split())
def n(s): return unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
def words(s): return [w for w in re.findall(r"[a-z][a-z'\-]{2,}", n(s)) if w not in STOP]
def stem(w): return w[:6]
C=list(csv.DictReader(open('data/claims.csv',encoding='utf-8')))
T={}
def txt(k):
    if k not in T:
        p=os.path.join(cache,f'ref{k:03d}.txt')
        T[k]=re.sub(r'\s+',' ',open(p,encoding='utf-8',errors='replace').read()) if os.path.exists(p) else ''
    return T[k]
def keytoks(s):
    k=set(re.findall(r'\b1[5-9]\d\d\b|\b20\d\d\b',s))
    k|=set(re.findall(r'\b\d+(?:[.,]\d+)?\b',s))
    for q in re.findall(r'"([^"]{3,80})"',s): k.add(q)
    for m in re.findall(r"\b([A-Z][a-zA-Z\u00C0-\u017F'\-]+(?:\s+(?:de|van|der|von|la|le)?\s*[A-Z][a-zA-Z\u00C0-\u017F'\-]+)*)",s):
        if m.split()[0].lower() not in STOP and len(m)>2: k.add(m)
    return sorted(k)
fo=open(out,'w')
for c in C:
    cites=[int(x) for x in c['cites'].split()] if c['cites'].strip() else []
    rec={'id':c['claim_id'],'text':c['text'],'cites':cites}
    if not cites: rec['uncited']=True; fo.write(json.dumps(rec)+'\n'); continue
    U=' '.join(n(txt(k)) for k in cites)
    rec['readable']=[k for k in cites if len(txt(k))>0]
    miss=[]
    for t in keytoks(c['text']):
        tt=n(t)
        if tt in U: continue
        if all(stem(w) in U for w in words(t)) and words(t) and not re.search(r'\d',t): continue
        miss.append(t)
    rec['missing']=miss
    sw=set(stem(w) for w in words(c['text']))
    ex=[]
    for k in cites:
        S=txt(k)
        if not S: continue
        L=len(S); best=[]
        step=120; win=320
        for i in range(0,max(1,L-win),step):
            seg=S[i:i+win]; sc=len(sw & set(stem(w) for w in words(seg)))
            best.append((sc,i))
        best.sort(reverse=True)
        picked=[]
        for sc,i in best:
            if all(abs(i-j)>win for _,j in picked): picked.append((sc,i))
            if len(picked)==2: break
        for sc,i in picked: ex.append({'ref':k,'score':sc,'of':len(sw),'text':S[i:i+win]})
    rec['excerpts']=ex
    fo.write(json.dumps(rec)+'\n')
print('ok')
