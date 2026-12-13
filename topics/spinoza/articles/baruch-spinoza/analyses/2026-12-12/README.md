# Baruch Spinoza: audit pass 2 (2026-12-12)

Back to the [Spinoza topic](../../../../README.md) · [repo README](../../../../../../README.md) · Pass 1: [2026-10-15 run](../2026-10-15/README.md)

Every flag here is a **lead to check, not a verdict**.

> **Self-check, 2026-12-12 (same day).** A second pass over this report found errors, now fixed: C328 and C364 were marked supported but each has a clause no readable cited source shows (now partly supported); C383 was counted as supported while named as an error (now partly supported); spot-checking carried rows moved C274 from unsupported to partly supported; C223 has a second bad example (generosity is not among the 48 definitions); and the fetch gap was not a 400 s cap problem, because the Wayback fallback returned no data for every source. Counts below are the corrected ones. The first version is commit d0dadee. The article's text, the source's text, and the audit's reading are kept in separate columns. All judgments were made by one Grok Bot session. No person checked any row, and no step was blind.

## Full re-read, 2026-12-12 (supersedes the carried-forward counts below)

Jason asked for a ground-up re-read of the 385 carried rows. Every one of the 401 sentences now has a verdict set this pass against source text fetched or cached this pass ([data/pass2_full_verdicts.csv](data/pass2_full_verdicts.csv)). **0 rows are carried forward.** Every flag is still a lead to check, not a verdict.

**How it was judged (plain account).**
- `scripts/evidence_full.py` pulled, for each cited sentence, the best-matching windows from each cited source and listed the dates, numbers, names and quoted phrases that do not appear anywhere in the cited source text.
- 75 rows were read by this Grok Bot session against those excerpts, targeted searches of the source file, or the Elwes *Ethics* (29 of the first 30 cited sentences, the Part III block, the changed sentences, the named errors, and every row the model called unsupported or miscited).
- 225 rows were classified by a small decision model reading the same excerpts with the same written criteria, and were **not** each re-read by hand. Treat those verdicts as a first screen. Of the 36 rows the model called unsupported or miscited, this session kept 16 and changed 20 (14 on reading, 6 to unverifiable because their only source was an abstract or landing page); one model 'supported' call (C038) was also overruled. So the model rows carry real error.
- 27 rows are unverifiable by rule: none of their cited sources gave readable text, or the only text was a publisher abstract or landing page.
- Criteria: supported = every substantive claim in the sentence is in the readable cited source(s); partly supported = core claim there, but a date, name, quote or detail is missing or overstated; unsupported = contradicted, or main point absent; miscited = source about something else; unverifiable = no readable source text.
- `scripts/build_full_verdicts.py` fails unless all 401 rows are present and every stored source excerpt is a verbatim substring of its cached source file (0 failures). `scripts/build_pass2_checks.py` re-verified the 19 quotes in `data/pass2_checks.csv`.

**Sources.** Readable text for 154 of 169 sources, up from 107: 109 full pages fetched on 2026-12-12 ([39] recovered with browser-like headers, [141] via a second fetcher), 2 short location pages ([42], [43]), 6 Oxford abstract pages ([21], [24], [37], [41], [114], [117]; abstracts only), and 37 sources whose live fetch failed today but whose same URL was cached by pass 1 on 2026-10-15 (marked as such). Wayback still returned HTTP 000. For judging, these were treated as abstract or landing pages, not as source text: [8], [11], [21], [24], [33], [37], [41], [56], [76], [108], [109], [111], [114], [117], [129]. 15 sources stay unreadable: [4], [7], [31], [35], [94], [95], [97], [120], [125], [127], [152], [153], [157], [161], [169]. Full record: [data/fetch_log_full.csv](data/fetch_log_full.csv).

| Verdict | Pass 1 as linked (2026-10-15) | Pass 2 carried forward (2060b5c) | Pass 2 full re-read |
|---|---:|---:|---:|
| supported | 30 | 140 | 103 |
| partly supported | 81 | 129 | 179 |
| unsupported | 73 | 36 | 18 |
| miscited | 94 | 0 | 0 |
| unverifiable | 47 | 22 | 27 |
| uncited | 76 | 74 | 74 |

**122 of 401 rows changed** from the carried-forward pass 2: supported to partly supported 56; unsupported to partly supported 23; partly supported to supported 22; partly supported to unsupported 7; partly supported to unverifiable 4; unverifiable to partly supported 4; unsupported to unverifiable 3; supported to unverifiable 2; supported to unsupported 1. Most of the shift is stricter scoring: many pass 1 'supported' rows hold their core claim but have a date, name or detail the cited text does not show.

**Notable rows (article / source / audit read).**
- **C120.** Article: interred 25 February 1677 in the Nieuwe Kerk "near the tomb of Grotius" [50]. Source ([50], pass 1 cache): "Spinoza was buried on 25 February in a rented vault in the Nieuwe Kerk, The Hague, close to the grave of Johan de Witt." Read: partly supported; the source names de Witt, not Grotius.
- **C173, C177.** Article: Spinoza's example is 2 + 2 = 4 [71]. Elwes E2P40 note 2: "everyone can see that the fourth proportional is six". Read: unsupported (example misstated).
- **C038.** Article: decree read in Hebrew and Portuguese with curses from Deuteronomy [19]. The cited text does not show those three details. Read: partly supported (carried pass 2 had unsupported; the model screen said supported, overruled here).
- **C278.** Article: the Bible's authors accommodated their teaching to ordinary people [46]. No "accommodat" or equivalent passage in [46] (SEP political philosophy entry). Read: unsupported (carried pass 2 had supported). The claim is a standard reading of the TTP; the citation does not carry it.
- **C300, C374.** Influence on Hegel and Einstein [60]; Mendelssohn and the Haskalah [142]: those names are not in the cited text. Read: unsupported.
- **C368.** "1678 papal condemnation" [137]–[139]: not in the cited text. Read: partly supported (the d'Holbach/underground thread is there in part).
- **C383.** "1929 interview" [148][149]: [148]: "Einstein, when asked by Rabbi Herbert S. Goldstein whether he believed in God, responded:" Read: partly supported.
- **C223, C221, C220, C222, C209, C328, C364:** as in the table further down; unchanged by the full re-read.
- **Upgrades:** 22 rows moved from partly supported to supported and 23 from unsupported to partly supported, mostly because a source unreadable in pass 1 (for example [6], [39], [144]) now reads.

**Limits of the full re-read.** One Grok Bot session plus a small decision model; nothing blind or independent, and no person checked a row. Excerpt retrieval can miss the passage that supports a claim, which biases toward partly supported. Pass 1 repeat checks agreed on 55–68% of rows, so expect the fine counts to move on a second reader. TTP, TP and letters were judged against the cited secondary pages, not a primary text.

The sections below are the earlier carried-forward version of this report, kept for the record; their counts are superseded by the table above.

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
- For the 387 unchanged sentences outside the Part III block (cited or uncited), the pass 1 "vs intended" verdict now serves as the as-linked verdict; every marker on them links to pass 1's intended URL. These rows are **carried forward**: the text and source URLs match pass 1, and they were not re-read this pass, except for a 17-row spot check ([data/pass2_spotcheck.csv](data/pass2_spotcheck.csv)) that moved 2 of them (C274, C383). 385 rows remain carried without a re-read.
- The 11 sentences in the repaired offset block, the 3 changed sentences, and the pass 1 named errors that rest on the *Ethics* were read again against the Elwes text or a fresh fetch of the source. They are in [data/pass2_checks.csv](data/pass2_checks.csv).
- `scripts/build_pass2_checks.py` fails unless every source quote in that file is a verbatim substring of the named text.
- Sources were fetched again with `grokaudit.py fetch`, then `scripts/refetch.py` (live curl, then a Wayback fallback). Readable text (more than 1,500 bytes) was found for 107 of 169 sources, against 128 of 153 in pass 1. The refetch ran under a 400 s cap and stopped after ref 128, but the cap was not the real limit: all 47 refetch attempts in `data/fetch_log.csv` that failed live also got Wayback HTTP 000 (no response), and a Wayback control request from the same machine also got no response on the self-check. So Wayback gave nothing this pass, for refs below 129 as well as above. 15 of refs 129-169 have no readable text (129, 131, 134, 140, 141, 144, 145, 152, 153, 155, 157, 158, 161, 166, and the malformed #169). On the self-check, a different fetcher read [144] engelsbergideas and [39] workersliberty (both failures here); the others still returned 403, 500, 202 or a stub. The 21-source drop from pass 1 is mostly this Wayback outage, not changes at the sources. The cache is not committed because it holds third-party text; [data/source_cache_manifest.csv](data/source_cache_manifest.csv) gives the bytes and sha256 of each cached file.

**Working counts, as linked (401 sentences)**

| Verdict | Pass 1 as linked (2026-10-15) | Pass 2 as linked (2026-12-12) | Basis of pass 2 count |
|---|---:|---:|---|
| supported | 30 | 140 | 132 carried + 7 re-judged + 1 changed (C398) |
| partly supported | 81 | 129 | 121 carried + 4 re-judged + 2 changed (C328, C364) + 2 spot-checked (C274, C383) |
| unsupported | 73 | 36 | carried (C274 moved out) |
| miscited | 94 | 0 | the offset is repaired |
| unverifiable | 47 | 22 | carried |
| uncited | 76 | 74 | C328 and C398 now cited |

Pass 1's repeat checks agreed on 55–68% of rows, so the fine counts are approximate. The big shift, from 94 miscited to 0, comes from the site's own repair, not from a change in how the checker judges. It is a structural fact anyone can check in `data/sources.csv`.

**Re-read this pass (19 rows in [data/pass2_checks.csv](data/pass2_checks.csv), 18 sentences; C398 has two source rows):**

| Claim | Article says (cite) | Source says | Audit read (lead) |
|---|---|---|---|
| C211 | affects are modifications of the body that increase or diminish its power of acting [81] | E3D3: "By emotion I mean the modifications of the body, whereby the active power of the said body is increased or diminished, aided or constrained, and also the ideas of such modifications." | supported |
| C215–C219 | desire, joy and sadness, love and hate, active and passive affects [83]–[87] | E3P9 note: "Desire is appetite with consciousness thereof."; E3P11 note (pleasure/pain as passive transitions); E3P13 note (love and hate); E3P1 | supported (Elwes "pleasure/pain" = Curley "joy/sadness") |
| C212 | affects arise necessarily, not from arbitrary volition [82] | E3 Preface: "Thus the passions of hatred, anger, envy, and so on, considered in themselves, follow from this same necessity and efficacy of nature" | supported |
| C220 | passions subject people to "bondage", "waves of the sea driven by contrary winds" [88] | E3P59 note has the simile. "Bondage" is the Part IV term. | partly supported |
| C221 | the force of passions "equals that of adequate ideas" [89][90] | E3P59: "Among all the emotions attributable to the mind as active, there are none which cannot be referred to pleasure or desire." The "equals" clause was not found in E3P59, and a keyword search did not find it in [90]. | partly supported / possible overstatement |
| C222 | rejects Cartesian voluntarism; mitigation by stronger opposing affects [82] | Preface: "the illustrious Descartes, though he believed, that the mind has absolute power over its actions". The opposing-affects rule is E4P7, not the Preface. | partly supported |
| C223 | 48 affects "(e.g., wonder, contempt, generosity)" [91] | DefAff IV, explanation: "hence, I do not include wonder among the emotions". Contempt (V) is added "by the same motive". The list does run to XLVIII, but generosity (Elwes "highmindedness") is not in it; it is defined in the E3P59 note. | partly supported: Spinoza does not count the first two as affects (they are in the numbered list anyway), and the third is not in the list. Pass 1 had this row supported. |
| C328 | Letters 45–46 (1671) on optics; Leibniz visited in 1676 [112][113][114] | [113] Lettre 46 discusses "l’ouverture des lentilles". [112] is a spinozaweb page dated 1671.10.05, Leibniz to Spinoza. [114] returned HTTP 403. Neither readable source has the 1676 visit. | partly supported (was "supported" before the self-check) |
| C364 | Leibniz visit 18–21 Nov 1676; took parallelism into pre-established harmony; rejected necessitarianism [133][134][39] | [133]: "And so, from 18 to 21 November Leibniz visited Spinoza." [133] also has Leibniz avoiding the "precipice" of necessity. Pre-established harmony is not in [133] or [39]; [134] returned HTTP 403. | partly supported (was "supported" before the self-check; the date fix holds) |
| C398 | 2011 request; four-scholar committee; Toledano, Dec 2015 [162][163] | [162]: "In 2011, a member of the Amsterdam Portuguese-Jewish congregation asked for a reconsideration of the ban". [163]: Toledano "said he had neither the authority nor the will to rescind the measure" | supported |
| C274 | TTP written 1665–1669, published anonymously in Amsterdam in 1670 by Rieuwertsz [6] | fresh [6]: "was published anonymously in 1670". No 1665–1669 or Rieuwertsz. | partly supported (pass 1: unsupported, source then unreachable) |
| C383 | Einstein "in a 1929 interview" [148][149] | [148]: "Einstein, when asked by Rabbi Herbert S. Goldstein whether he believed in God, responded:" No 1929, no interview. | partly supported (pass 1 counted it supported while naming the error) |
| C173, C177 | Spinoza's example is 2 + 2 = 4 [71] | Elwes E2P40 note 2: "everyone can see that the fourth proportional is six" | still unsupported (the example is misstated) |
| C209 | "acting according to the laws of one's own nature" cited to Part IV, Prop. 37 [80] | Elwes E4P18 note: "as virtue is nothing else but action in accordance with the laws of one's own nature" | still a wrong locator |

**Pass 1 named errors whose text is unchanged.** C120 (burial "near the tomb of Grotius"; the pass 1 source has de Witt) was not re-read: [50] EMLO did not fetch this pass. C368 ("1678 papal condemnation"; no cited source supports it) was spot-checked below. C383 (Einstein's line called "a 1929 interview") was re-read on the self-check and is in the table above. Their sentences and linked URLs are unchanged, so pass 1's findings in [RECHECK.md §4](../2026-10-15/RECHECK.md) still apply. A spot check of this pass's cache for [137]–[139] found no "1678" or papal condemnation of Spinoza. [138] mentions the Papal Index only for a 1738 listing of a different book.

## 3. Omissions and framing (leads)

These are readings, not counts.
- **The edits are factual repairs.** The three changed sentences fix dates and add sources. No interpretive sentence changed. The framing notes from pass 1 still apply: "pantheism" is used without the pantheism/panentheism/atheism debate (C368, C383), and d'Holbach and the French Revolution are linked to Spinozism without a cited source (C368).
- **Affects taxonomy.** C223 lists wonder as one of the 48 affects. Spinoza keeps only three primary affects (desire, pleasure, pain) and says outright that wonder is not an affect; he adds contempt for the same reason. Generosity, the third example, is not in the list of 48 at all (it is defined in the E3P59 note). That is a small slip, but it runs against the primary text the article now links.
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
- **Side finding for the circumcision run:** the same "who" artifact (a lowercase `who` span on an `appeals_to_source` edge) appears in 33 of the 426 appeal-to-authority leads; in 30 of them it is the only authority cue, so those 30 are pure artifacts (the run's 57 uppercase `WHO` spans are the real World Health Organization) in `topics/circumcision/dry_runs/2026-10-28_idea_detection_full/`. Those files were not changed in this pass.

## 5. Compared with pass 1

- **New:** a fresh snapshot and diff. The offset repair was confirmed marker by marker against pass 1's intended URLs (375/388 match). The 11-sentence Part III block was re-judged against the anchors Grokipedia added. Pass 1's n−1 reading of that block was wrong; the missing entries were Wikisource anchors. The three edited sentences were verified. This pass also ran the first idea_detection flat and nested scan of this article.
- **Refined:** C223 drops from supported (pass 1, vs intended) to partly supported (wonder and contempt are excluded, and generosity is not in the list). C221 and C222 are now partly supported, with locator notes. Self-check: C274 and C383 move to partly supported.
- **Not redone:** a full re-read of the carried rows. 385 of 401 verdicts are still pass 1's, and the spot check moved 1 of 14 randomly drawn carried rows (C274), plus C383, a known inconsistency, so some carried verdicts are probably off. Material outside the *Ethics* (TTP, TP, letters) is still not checked against a primary text.

## 6. Limits

- One Grok Bot session made every judgment. This was not blind and not independent.
- The carried-forward verdicts rest on pass 1's agreement rates (55–68%).
- 62 of 169 sources gave no readable text this pass (paywalls, 403s, bot walls, and a Wayback fallback that returned nothing); they were not read.
- idea_detection has 13 pilot patterns and a regex extractor. The IR `extractor.kind` field says `llm` only because the schema allows just `llm` or `human`; no model call was made.

## Files

| Path | What |
|---|---|
| `DIFF.md` | 2026-10-15 vs 2026-12-12 sentence and source diff |
| `data/claims.csv`, `sources.csv`, `structure.json`, `offset_probe.csv` | `grokaudit.py parse` of the snapshot |
| `data/marker_mapping_vs_pass1.csv` | per-marker URL now vs pass 1 intended URL |
| `data/pass2_checks.csv` | the 19 rows re-read this pass (incl. self-check changes) |
| `data/pass2_full_verdicts.csv` | full re-read: verdict for all 401 sentences, prior verdicts, how judged, verbatim source excerpt, note |
| `data/fetch_log_full.csv` | fetch status and method for all 169 sources (full re-read) |
| `data/pass2_spotcheck.csv` | self-check spot check of 17 carried rows (14 drawn at random by verdict, seed 1212, plus C120, C368, C383) |
| `data/fetch_log.csv`, `data/source_cache_manifest.csv` | refetch record, cache hashes |
| `scripts/` | diff, md, refetch and check builders |
| `idea_detection/` | passages, IRs, flat `out/`, `contexts.jsonl`, `nested_out/`, tools |
