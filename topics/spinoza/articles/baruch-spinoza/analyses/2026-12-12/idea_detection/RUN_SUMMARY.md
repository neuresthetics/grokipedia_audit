# idea_detection run: Baruch Spinoza, 2026-12-12

Part of [Spinoza pass 2](../README.md). Every row is an assist lead (a lead to check), not a hand verdict.

- **fallacy_catalog:** `1bfbd615bc6446cd9988d45c1bcc6f0d793143b8` (main). The `idea_detection/` package is unchanged since `f304b80`. The package was not modified.
- **Input:** `passages.jsonl` has 401 rows, one per sentence of the 2026-12-12 snapshot (`../data/claims.csv`), with ` [n]` markers re-added.
  - Fields: `id` (`spin-baruch-spinoza-sNNNN`), `passage`, `article`, `claim_id`, `section`, `source`.
  - This is a raw carve of the snapshot. It is not a curated argument inventory, unlike the circumcision run.
- **IRs:** `tools/extract_idea_irs.py` writes them to `irs/` (401 files, schema ok 401, errors 0).
  - The script is the circumcision cue extractor; only its paths changed.
  - It is regex-based and makes no model calls. `extractor.kind: llm` appears only because the schema enum allows just `llm` or `human`.

## Flat L0

`tools/run_flat.py . <fallacy_catalog>` calls `python3 -m idea_detection --json` on each IR and `--method-record --method-format jsonl` on `irs/`.

| Metric | N |
|---|---:|
| Passages | 401 |
| Atom rows `flag` | 0 |
| Atom rows `possible_issue` | 27 |
| Atom rows `no_issue` | 5186 |
| Passages with any possible_issue | 27 |

By entry: appeal-to-authority 25, hasty-generalization 2. Outputs: `out/leads.json`, `out/check_reports.json`, `out/method_records.jsonl`, `out/counts.json`.

## Nested peel

`tools/build_contexts.py .` writes `contexts.jsonl` with 62 records:
- 27 `snapshot_window` records (`full: true`): the lead sentence ±3 sentences from the same snapshot, capped at about 1500 chars.
- 35 `cite` records: list title and URL from `../data/sources.csv`.

No outside facts were added.

```
cd <fallacy_catalog checkout>
python3 -m idea_detection.nested --context-map <run>/contexts.jsonl --method-record --json <run>/nested_out/lead_irs
```

| | N |
|---|---:|
| seeds | 27 |
| survives | 0 |
| breaks → flagged | 2 (C332, C351: hasty-generalization) |
| breaks → open | 25 |
| max depth | 2 (26 trees at depth 1, 1 at depth 2) |
| checked nodes | 57 |

Outputs: `nested_out/trees.json`, `leads_nested.json`, `method_records.jsonl`, `counts.json`.

## Manual read (Grok Bot, one session)

- **19 of 25 appeal-to-authority leads:** the extractor's `WHO` cue is case-insensitive, so the relative pronoun "who" is read as a source (`appeals_to_source` quote = `who`). Not a fault in the article.
- **6 more:** "citing ..." reports of reasons that historical actors gave (C002, C094, C108, C400), and "according to ..." phrases (C209, C298). Not authority appeals.
- **2 flagged:** C332 and C351 report Spinoza's own general claims, so the hasty-generalization pattern is a false positive on both. C332 does carry an uncited speculation ("possibly influenced by his philosophical monism"), which is a citation lead, not a fallacy.
- **Net:** no reasoning-pattern lead survives a manual read. The scan's 13 pilots do not cover the citation and fidelity faults found in the source check.
