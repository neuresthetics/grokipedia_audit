# Baruch Spinoza: audit pass 2 (2026-12-12)

Back to the [Spinoza topic](../../../../README.md) · [repo README](../../../../../../README.md) · Pass 1: [2026-10-15 run](../2026-10-15/README.md)

Every flag here is a **lead to check, not a verdict**. The article's text, the source's text, and the audit's reading are kept in separate columns. All judgments were made by one Grok Bot session. No person checked any row, and no step was blind.

## Scope

- **Article:** https://grokipedia.com/page/Baruch_Spinoza. `curl` on 2026-12-12 returned HTTP 200 with no redirect, 106,338 bytes. That is much smaller than the 631,317 bytes on 2026-10-15, but `grokaudit.py parse` still finds the full article.
- **Snapshot:** `../../snapshots/2026-12-12.html` (sha256 `ddba5c0231f87468e2dba578d60ce26b25e7909ef5e4da3cd56d5385d95d2d2a`) and `.md` (sha256 `10eb28eb0514032844021fa293366178b9c8010bacd94a6a731df0fa92dd58b2`).
- **Parse:** 401 sentences (327 cited, 74 uncited), 396 inline markers, 169 list sources, highest inline number 168, 0 dangling markers.
- **Primary text:** Elwes *Ethics*, the same pinned file as pass 1 (grokAlign `90340d1`, `The Ethic.txt`, sha256 `43845011b8f98b585e9a7ba74673cec243cb85dedb70f8ca1421e4cc39568621`, re-hashed this pass).
- **Fallacy tooling:** [fallacy_catalog](https://github.com/neuresthetics/fallacy_catalog) at `1bfbd615bc6446cd9988d45c1bcc6f0d793143b8` (main, 2026-12-06). The `idea_detection/` package was last changed in `f304b80`, the same code as the circumcision nested run. substance_lens was not used.

## 1. What changed in the article since pass 1

Full diff: [DIFF.md](DIFF.md), made by `scripts/diff_snapshots.py`.

- 398 of 401 sentences have the same text. Three sentences changed:
  - **C328:** "Letters to Gottfried Wilhelm Leibniz (late 1670s) touch on infinite attributes and the soul's immortality..." (uncited) became "Letters exchanged with Gottfried Wilhelm Leibniz in 1671 (Letters 45–46) concern optics and lens design; Leibniz later visited Spinoza in The Hague in 1676." [112][113][114]
  - **C364:** the date of Leibniz's visit changed from "November 4, 1676" to "November 18–21, 1676". It is now cited [133][134][39].
  - **C398:** "in 2012 ... a group of Dutch Jews debated lifting it" (uncited) became the 2011 request, the four-scholar committee, and Chief Rabbi Pinchas Toledano at a December 2015 symposium. It is now cited [162][163].
- **Source list:** 153 entries became 169. Merriam-Webster "Spinozism" moved from #153 to #5. Ten Wikisource *Ethics* Part III anchors were added at #81–#89 and #91. New sources were also added for the three changed sentences.
- **The footnote offset is repaired.** Pass 1 found that inline [6]–[90] pointed one entry too high, [91]+ pointed ten too high, and nine markers pointed past the end of the list. Now:
  - For the 388 markers on unchanged sentences, 375 link to the same URL that pass 1 had judged as the intended source ([data/marker_mapping_vs_pass1.csv](data/marker_mapping_vs_pass1.csv)).
  - The other 13 markers are all in C211–C223 (the Part III affects block). There, the repair did not use the n−1 sources pass 1 had inferred. It added new Wikisource anchors instead. Those 11 sentences were re-judged (section 2).
  - No marker dangles.

## 2. Source and claim verification

**Method, as done.**
- For the 387 unchanged sentences whose markers now link to pass 1's intended URLs, the pass 1 "vs intended" verdict now serves as the as-linked verdict. These rows are **carried forward**: the text and source URLs match pass 1, and they were not re-read this pass.
- The 11 sentences in the repaired offset block, the 3 changed sentences, and the pass 1 named errors that rest on the *Ethics* were read again against the Elwes text or a fresh fetch of the source. They are in [data/pass2_checks.csv](data/pass2_checks.csv).
- `scripts/build_pass2_checks.py` fails unless every source quote in that file is a verbatim substring of the named text.
- Sources were fetched again with `grokaudit.py fetch`, then `scripts/refetch.py` (live curl, then a Wayback fallback). Refs 114, 134 and 166 returned HTTP 403 on the first fetch. Readable text (more than 1,500 bytes) was found for 107 of 169 sources, against 128 of 153 in pass 1. The refetch ran under a 400 s cap and stopped after ref 128, so refs 129 and up got no Wayback retry. This matters only for the rows re-read this pass, and all of their quoted sources were found. The cache is not committed because it holds third-party text; [data/source_cache_manifest.csv](data/source_cache_manifest.csv) gives the bytes and sha256 of each cached file.

**Working counts, as linked (401 sentences)**

| Verdict | Pass 1 as linked (2026-10-15) | Pass 2 as linked (2026-12-12) | Basis of pass 2 count |
|---|---:|---:|---|
| supported | 30 | 143 | 133 carried + 7 re-judged + 3 changed |
| partly supported | 81 | 125 | 121 carried + 4 re-judged |
| unsupported | 73 | 37 | carried |
| miscited | 94 | 0 | the offset is repaired |
| unverifiable | 47 | 22 | carried |
| uncited | 76 | 74 | C328 and C398 now cited |

Pass 1's repeat checks agreed on 55–68% of rows, so the fine counts are approximate. The big shift, from 94 miscited to 0, comes from the site's own repair, not from a change in how the checker judges. It is a structural fact anyone can check in `data/sources.csv`.

**Re-read this pass (17 rows in [data/pass2_checks.csv](data/pass2_checks.csv)):**

| Claim | Article says (cite) | Source says | Audit read (lead) |
|---|---|---|---|
| C211 | affects are modifications of the body that increase or diminish its power of acting [81] | E3D3: "By emotion I mean the modifications of the body, whereby the active power of the said body is increased or diminished, aided or constrained, and also the ideas of such modifications." | supported |
| C215–C219 | desire, joy and sadness, love and hate, active and passive affects [83]–[87] | E3P9 note: "Desire is appetite with consciousness thereof."; E3P11 note (pleasure/pain as passive transitions); E3P13 note (love and hate); E3P1 | supported (Elwes "pleasure/pain" = Curley "joy/sadness") |
| C212 | affects arise necessarily, not from arbitrary volition [82] | E3 Preface: "Thus the passions of hatred, anger, envy, and so on, considered in themselves, follow from this same necessity and efficacy of nature" | supported |
| C220 | passions subject people to "bondage", "waves of the sea driven by contrary winds" [88] | E3P59 note has the simile. "Bondage" is the Part IV term. | partly supported |
| C221 | the force of passions "equals that of adequate ideas" [89][90] | E3P59: "Among all the emotions attributable to the mind as active, there are none which cannot be referred to pleasure or desire." The "equals" clause was not found in E3P59, and a keyword search did not find it in [90]. | partly supported / possible overstatement |
| C222 | rejects Cartesian voluntarism; mitigation by stronger opposing affects [82] | Preface: "the illustrious Descartes, though he believed, that the mind has absolute power over its actions". The opposing-affects rule is E4P7, not the Preface. | partly supported |
| C223 | 48 affects "(e.g., wonder, contempt, generosity)" [91] | DefAff IV, explanation: "hence, I do not include wonder among the emotions". The list does run to XLVIII. | partly supported: the first example is one Spinoza excludes. Pass 1 had this row supported. |
| C328 | Letters 45–46 (1671) on optics [112][113][114] | [113] Lettre 46 discusses "l’ouverture des lentilles". [112] is a spinozaweb page dated 1671.10.05, Leibniz to Spinoza. [114] returned HTTP 403. | supported |
| C364 | Leibniz visit 18–21 Nov 1676 [133] | [133]: "And so, from 18 to 21 November Leibniz visited Spinoza." | supported (the old 4 Nov date is gone) |
| C398 | 2011 request; four-scholar committee; Toledano, Dec 2015 [162][163] | [162]: "In 2011, a member of the Amsterdam Portuguese-Jewish congregation asked for a reconsideration of the ban". [163]: Toledano "said he had neither the authority nor the will to rescind the measure" | supported |
| C173, C177 | Spinoza's example is 2 + 2 = 4 [71] | Elwes E2P40 note 2: "everyone can see that the fourth proportional is six" | still unsupported (the example is misstated) |
| C209 | "acting according to the laws of one's own nature" cited to Part IV, Prop. 37 [80] | Elwes E4P18 note: "as virtue is nothing else but action in accordance with the laws of one's own nature" | still a wrong locator |

**Pass 1 named errors whose text is unchanged.** These were carried forward and not re-read against the fresh cache: C120 (burial "near the tomb of Grotius"; the pass 1 source has de Witt), C368 ("1678 papal condemnation"; no cited source supports it), and C383 (Einstein's line called "a 1929 interview"; the pass 1 source gives it as a reply to Rabbi Goldstein). Their sentences and linked URLs are unchanged, so pass 1's findings in [RECHECK.md §4](../2026-10-15/RECHECK.md) still apply. A spot check of this pass's cache for [137]–[139] found no "1678" or papal condemnation of Spinoza. [138] mentions the Papal Index only for a 1738 listing of a different book.

## 3. Omissions and framing (leads)

These are readings, not counts.
- **The edits are factual repairs.** The three changed sentences fix dates and add sources. No interpretive sentence changed. The framing notes from pass 1 still apply: "pantheism" is used without the pantheism/panentheism/atheism debate (C368, C383), and d'Holbach and the French Revolution are linked to Spinozism without a cited source (C368).
- **Affects taxonomy.** C223 lists wonder as one of the 48 affects. Spinoza keeps only three primary affects (desire, pleasure, pain) and says outright that wonder is not an affect. That is a small slip, but it runs against the primary text the article now links.
- **"Rational appetite" (C351, [122]).** The article defines human essence as a "rational appetite". In E3P9 note, appetite is "nothing else but man's essence" with no "rational" qualifier. Lead to check.
- **C332, uncited speculation.** It says Spinoza's Hebrew grammar was "possibly influenced by his philosophical monism", with no cite.

## 4. Reasoning scan (fallacy_catalog idea_detection)

Run record: [idea_detection/RUN_SUMMARY.md](idea_detection/RUN_SUMMARY.md).
- **Flat L0 pass:** 401 passages, 401 IRs that pass the schema, 0 extract errors. Results: 0 `flag` and 27 `possible_issue`, on 27 passages (appeal-to-authority 25, hasty-generalization 2).
- **Nested peel** (`--context-map contexts.jsonl --method-record`, no depth cap): 27 seeds, 0 survive, 27 break (2 flagged, 25 open). Max depth 2; 26 trees reach depth 1 and 1 reaches depth 2.
- **Manual read of all 27: none is a reasoning fault in the article's own voice.**
  - 19 of the 25 appeal-to-authority leads come from an extractor artifact. The cue regex matches the relative pronoun "who" as WHO, the World Health Organization (for example C001, "parents who had immigrated").
  - The other 6 are reports of reasons that historical actors gave ("citing his 'abominable heresies'", "citing concerns that public teaching might constrain...") or uses of "according to" ("living according to reason's necessity").
  - The 2 flagged hasty-generalization breaks are C332 ("nearly all Hebrew words function as nouns ... except for a few particles") and C351 (the conatus doctrine). Both report Spinoza's own general claims; the article is not generalizing from a sample.
  - The scan's value here is negative evidence. Spinoza's problems are citation and fidelity problems, not argument-pattern problems that 13 regex-driven pilots can see.
- **Side finding for the circumcision run:** the same "who" artifact appears in 33 of the 426 appeal-to-authority leads in `topics/circumcision/dry_runs/2026-10-28_idea_detection_full/`. Those files were not changed in this pass.

## 5. Compared with pass 1

- **New:** a fresh snapshot and diff. The offset repair was confirmed marker by marker against pass 1's intended URLs (375/388 match). The 11-sentence Part III block was re-judged against the anchors Grokipedia added. Pass 1's n−1 reading of that block was wrong; the missing entries were Wikisource anchors. The three edited sentences were verified. This pass also ran the first idea_detection flat and nested scan of this article.
- **Refined:** C223 drops from supported (pass 1, vs intended) to partly supported (the wonder exclusion). C221 and C222 are now partly supported, with locator notes.
- **Not redone:** a full re-read of all 387 carried rows. Material outside the *Ethics* (TTP, TP, letters) is still not checked against a primary text.

## 6. Limits

- One Grok Bot session made every judgment. This was not blind and not independent.
- The carried-forward verdicts rest on pass 1's agreement rates (55–68%).
- Paywalled and 403 sources (114, 134, 166 on first fetch) were not read.
- idea_detection has 13 pilot patterns and a regex extractor. The IR `extractor.kind` field says `llm` only because the schema allows just `llm` or `human`; no model call was made.

## Files

| Path | What |
|---|---|
| `DIFF.md` | 2026-10-15 vs 2026-12-12 sentence and source diff |
| `data/claims.csv`, `sources.csv`, `structure.json`, `offset_probe.csv` | `grokaudit.py parse` of the snapshot |
| `data/marker_mapping_vs_pass1.csv` | per-marker URL now vs pass 1 intended URL |
| `data/pass2_checks.csv` | the 17 rows re-read this pass |
| `data/fetch_log.csv`, `data/source_cache_manifest.csv` | refetch record, cache hashes |
| `scripts/` | diff, md, refetch and check builders |
| `idea_detection/` | passages, IRs, flat `out/`, `contexts.jsonl`, `nested_out/`, tools |
