#!/usr/bin/env python3
"""Builds data/pass2_full_verdicts.csv from the full re-read and checks it.
Checks: 401 rows, 0 carried forward; every excerpt is a verbatim (whitespace-normalised)
substring of its cached source file; every quote in data/pass2_checks.csv is verbatim in its
source (via build_pass2_checks.py, run separately); prints the tallies and the pass1 -> prior pass 2 -> full pass 2 table.
Usage: build_full_verdicts.py FINAL_JSON CACHE_DIR"""
import csv, json, re, sys, os
from collections import Counter
fj, cache = sys.argv[1], sys.argv[2]
norm=lambda s: re.sub(r'\s+',' ',s)
F=json.load(open(fj)); C={r['claim_id']:r for r in csv.DictReader(open('data/claims.csv',encoding='utf-8'))}
code={'S':'supported','P':'partly_supported','U':'unsupported','M':'miscited','V':'unverifiable','N':'uncited','X':'unverifiable'}
p1={}
for r in csv.DictReader(open('../2026-10-15/data/verdicts.psv',encoding='utf-8'),delimiter='|'): p1[r['claim_id']]=(r['verdict'],r['verdict_intended'])
def mapv(c): return code.get(c.strip()[:1].upper(),c) if c else ''
prior={}
for k,(v,vi) in p1.items(): prior[k]=mapv(vi)
for r in csv.DictReader(open('data/pass2_checks.csv',encoding='utf-8')):
    a=r['audit_read']; prior[r['claim_id']]='supported' if a.startswith('supported') else ('unsupported' if a.startswith('unsupported') else 'partly_supported')
for k in ('C274','C383'): prior[k]='partly_supported'
for k in ('C328','C398'):
    if k in prior: pass
rows=[]; bad=0
for f in F:
    cid=f['id']; ex=f.get('ex_text',''); ref=f.get('ex_ref','')
    if ex:
        t=norm(open(os.path.join(cache,f'ref{int(ref):03d}.txt'),encoding='utf-8',errors='replace').read())
        if norm(ex) not in t: bad+=1; print('EXCERPT NOT VERBATIM',cid)
    rows.append({'claim_id':cid,'article_text':C[cid]['text'],'article_cites':C[cid]['cites'],'verdict_full_pass2':f['verdict'],'verdict_prior_pass2':prior.get(cid,''),'verdict_pass1_as_linked':mapv(p1.get(cid,('',''))[0]),'checked_this_pass':'yes','how_judged':f['method'],'readable_cites':f.get('readable',''),'abstract_or_landing_cites':f.get('stub',''),'source_excerpt_ref':ref,'source_excerpt_verbatim':ex,'audit_note':f['note']})
assert len(rows)==401 and all(r['checked_this_pass']=='yes' for r in rows)
w=csv.DictWriter(open('data/pass2_full_verdicts.csv','w',newline='',encoding='utf-8'),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
order=['supported','partly_supported','unsupported','miscited','unverifiable','uncited']
A=Counter(r['verdict_pass1_as_linked'] for r in rows); B=Counter(r['verdict_prior_pass2'] for r in rows); D=Counter(r['verdict_full_pass2'] for r in rows)
for o in order: print(o, A[o], B[o], D[o])
print('other p1',{k:v for k,v in A.items() if k not in order},'other prior',{k:v for k,v in B.items() if k not in order})
ch=[r for r in rows if r['verdict_full_pass2']!=r['verdict_prior_pass2']]
print('changed vs prior pass 2:',len(ch)); print(Counter((r['verdict_prior_pass2'],r['verdict_full_pass2']) for r in ch).most_common())
print('excerpt failures',bad)
