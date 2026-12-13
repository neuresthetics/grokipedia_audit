#!/usr/bin/env python3
"""Context map for the nested peel, same record kinds as the circumcision run
(topics/circumcision/dry_runs/2026-10-28_idea_detection_full/CONTEXT_MAP_README.md):
- snapshot_window: the lead sentence plus up to 3 sentences either side from the same
  2026-12-12 snapshot (grokaudit claims.csv), clamped to ~1500 chars, full=true.
- cite: one per [n] marker, expand = source-list title + URL from data/sources.csv
  (target_id = the IR's appeals_to_source edge id if present, else ref-n).
No outside facts are added. Usage: build_contexts.py RUN_DIR"""
import csv, json, os, sys
run = os.path.abspath(sys.argv[1]); data = os.path.join(run, "..", "data")
claims = list(csv.DictReader(open(os.path.join(data, "claims.csv"), encoding="utf-8")))
srcs = {r["n"]: r for r in csv.DictReader(open(os.path.join(data, "sources.csv"), encoding="utf-8"))}
idx = {f"spin-baruch-spinoza-s{int(r['claim_id'][1:]):04d}": i for i, r in enumerate(claims)}
leads = json.load(open(os.path.join(run, "out", "leads.json")))
ids = sorted({x["id"] for x in leads["flags"] + leads["possible_issues"]})
out = open(os.path.join(run, "contexts.jsonl"), "w"); n_sw = n_c = 0
for pid in ids:
    i = idx[pid]; lo, hi = max(0, i - 3), min(len(claims), i + 4)
    def txt(r): return r["text"] + ("" if not r["cites"] else " " + " ".join(f"[{c}]" for c in r["cites"].split()))
    win = [txt(claims[j]) for j in range(lo, hi)]
    while len(" ".join(win)) > 1500 and len(win) > 1:
        # drop the sentence farthest from the lead
        if (i - lo) >= (hi - 1 - i): win.pop(0); lo += 1
        else: win.pop(); hi -= 1
    out.write(json.dumps({"passage_id": pid, "kind": "snapshot_window", "full": True, "expand": " ".join(win)}) + "\n"); n_sw += 1
    ir = json.load(open(os.path.join(run, "irs", pid + ".json")))
    edges = [e["id"] for e in ir.get("edges", []) if e.get("kind") == "appeals_to_source" or e.get("type") == "appeals_to_source"]
    cites = claims[i]["cites"].split()
    for k, n in enumerate(cites):
        s = srcs.get(n)
        exp = f"[ref {n}]\n{s['title']}\n{s['url']}" if s else f"[ref {n}] MISSING from sources.csv"
        tid = edges[k] if k < len(edges) else f"ref-{n}"
        out.write(json.dumps({"passage_id": pid, "kind": "cite", "target_id": tid, "expand": exp}) + "\n"); n_c += 1
    if not cites:
        for e in edges:
            out.write(json.dumps({"passage_id": pid, "kind": "cite", "target_id": e, "expand": f"Citation peel for edge {e} (appeals_to_source). No [n] marker in passage; no source text resolved."}) + "\n"); n_c += 1
print(json.dumps({"lead_ids": len(ids), "snapshot_window": n_sw, "cite": n_c}))
