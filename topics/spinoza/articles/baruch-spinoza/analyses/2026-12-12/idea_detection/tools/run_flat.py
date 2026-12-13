#!/usr/bin/env python3
"""Flat L0 idea_detection run over irs/*.json; writes out/check_reports.json, out/counts.json,
out/leads.json, out/method_records.jsonl. Calls the fallacy_catalog CLI (read-only).
Usage: run_flat.py RUN_DIR FALLACY_CATALOG_DIR"""
import json, subprocess, sys, glob, os, collections
run, fc = os.path.abspath(sys.argv[1]), sys.argv[2]
irs = sorted(glob.glob(os.path.join(run, "irs", "*.json")))
out = os.path.join(run, "out"); os.makedirs(out, exist_ok=True)
reports = []
for p in irs:
    r = subprocess.run([sys.executable, "-m", "idea_detection", "--json", p], cwd=fc, capture_output=True, text=True)
    j = json.loads(r.stdout); reports.extend(j if isinstance(j, list) else [j])
json.dump(reports, open(os.path.join(out, "check_reports.json"), "w"))
c = collections.Counter(); leads = {"flags": [], "possible_issues": []}
for rep in reports:
    c["passages"] += 1; c["ok"] += bool(rep.get("ok"))
    vs = [x["verdict"] for x in rep.get("results", [])]
    for x in rep.get("results", []):
        c["atom_" + x["verdict"]] += 1
        if x["verdict"] == "flag": leads["flags"].append({"id": rep["passage_id"], "entry": x["entry_id"], "reason": x["reason"]})
        if x["verdict"] == "possible_issue": leads["possible_issues"].append({"id": rep["passage_id"], "entry": x["entry_id"], "reason": x["reason"]})
    c["passages_with_flag"] += "flag" in vs; c["passages_with_possible_issue"] += "possible_issue" in vs
json.dump(dict(c), open(os.path.join(out, "counts.json"), "w"), indent=2)
json.dump(leads, open(os.path.join(out, "leads.json"), "w"), indent=2)
r = subprocess.run([sys.executable, "-m", "idea_detection", "--method-record", "--method-format", "jsonl", os.path.join(run, "irs")], cwd=fc, capture_output=True, text=True)
rel = os.path.abspath(run)
open(os.path.join(out, "method_records.jsonl"), "w").write(r.stdout.replace(rel + "/", ""))
print(json.dumps(dict(c)))
print(collections.Counter(x["entry"] for x in leads["possible_issues"] + leads["flags"]))
