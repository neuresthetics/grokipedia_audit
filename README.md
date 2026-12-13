![Grok logo under a magnifying glass, over a grid of colored dots, one per sentence of the Spinoza audit](docs/img/header.jpg)

# Grokipedia Audit

**Overview.** This repo checks Grokipedia articles against the sources they cite. Grokipedia is xAI's AI-written encyclopedia. Its articles look well sourced, but an AI writer can attach a citation that doesn't say what the sentence claims, or let the numbering slip so that a footnote points to the wrong source. This repo looks for those problems one claim at a time and keeps the evidence next to every finding, so a reader can check the work without having to trust it.

## Contents

[Current results](#current-results) · [Work in progress](#work-in-progress) · [How it works](#how-it-works) · [Limitations](#limitations) · [Layout](#layout) · [Older files](#older-files)

## Current results

| Topic | Run | Summary |
|---|---|---|
| Circumcision | [fallacy_catalog benchmark, 2026-10-08](topics/circumcision/runs/2026-10-08_fallacy_catalog/README.md) ([walkthrough](topics/circumcision/runs/2026-10-08_fallacy_catalog/WALKTHROUGH.md)) | 58 articles checked for fallacies by three AI reviewers; flags are leads, not verdicts. |
| Spinoza | [pass 2, 2026-12-12](topics/spinoza/articles/baruch-spinoza/analyses/2026-12-12/README.md) (pass 1: [2026-10-15](topics/spinoza/articles/baruch-spinoza/analyses/2026-10-15/README.md)) | The live page fixed its footnote offset (0 miscited, down from 94). Working as-linked counts: 140 supported, 129 partly, 36 unsupported; 385 of 401 rows are carried from pass 1 without a re-read. Named content errors remain. idea_detection: 27 leads, none a reasoning fault on a manual read. |

![Spinoza headline chart: same 401 sentences, citations as linked vs with the footnote shift undone](docs/img/spinoza/2026-10-15/headline_content_vs_citations.png)

"Mostly accurate content" in the chart title is the assistant's reading of the bottom bar, not a measured label.

## Work in progress

| Topic | Status | Summary |
|---|---|---|
| Circumcision | [idea_detection dry runs, 2026-10-27/28](topics/circumcision/dry_runs/README.md) (commits [`368a337`](https://github.com/neuresthetics/grokipedia_audit/commit/368a337), [`1ade5c1`](https://github.com/neuresthetics/grokipedia_audit/commit/1ade5c1)) | Automated pass of fallacy_catalog's `idea_detection` checker over 2,616 argument passages: 0 hard flags and 452 `possible_issue` leads on 450 passages ([flat summary](topics/circumcision/dry_runs/2026-10-28_idea_detection_full/out/RUN_SUMMARY.md), catalog `bfcbc8b`). A nested re-check of the 450 with wider context: 1 survives, 449 break, of which 25 closed as hard flags and 424 remain open ([nested summary](topics/circumcision/dry_runs/2026-10-28_idea_detection_full/nested_out/RUN_SUMMARY.md), catalog `f304b80`). Assist leads, not verdicts. |
| Consciousness | [snapshots, 2026-10-17](topics/consciousness/README.md) (commit [`2a4faea`](https://github.com/neuresthetics/grokipedia_audit/commit/2a4faea)) | 18 Grokipedia pages saved with an article list and snapshot log. No checks run yet. |

## How it works

Each audit is done by a general-purpose AI agent that follows plain written instructions, with no custom framework or private vocabulary. The only score is the simple, documented point count in step 5. Each article goes through the same steps:

1. **Snapshot.** Save the article as it appeared on the day of the audit, because Grokipedia pages change.
2. **Claim and source.** For each claim, quote what the article says, then quote what the cited source actually says.
3. **Verdict.** Mark the claim *supported*, *miscited* (the source exists but doesn't say this), *unsupported* (the source contradicts it or gives nothing to check) or *uncited*. The article, the source and the judgment are kept as three separate things.
4. **Reasoning check.** Where an article argues rather than reports, its arguments are checked against [fallacy_catalog](https://github.com/neuresthetics/fallacy_catalog), a plain, sourced list of known logical fallacies. A flag is a lead for a reader to follow up, not a verdict.
5. **Survival scoring.** An AI model labels every sentence *pro*, *anti* or *not an argument*. Each argument starts with 3 points and loses 1 for each reviewer that flagged it. The result shows what share of each side's arguments went unflagged; unflagged means not flagged, not proven true. See the circumcision benchmark's [method](topics/circumcision/runs/2026-10-08_fallacy_catalog/survival/METHOD.md).
6. **Flagged pro arguments.** In the male circumcision articles, the pro arguments that lost at least one point are sorted by the kind of flaw the reviewers named, using fallacy_catalog's own categories. Each kind gets its share, how the move works, verbatim quotes, and the reply that exposes it, quoted from the catalog entry where it has one. Then each surviving pro argument loses 1 point for every flagged one it depends on as a premise, and in a third pass the remaining pro arguments are rechecked against the catalog, losing 1 point per fallacy flagged (both judged by AI models). Pro only: anti arguments were checked only in step 5 and were not put through pass 2 or pass 3, so comparing pro and anti after pass 3 is tilted against pro. See the circumcision benchmark's [write-up](topics/circumcision/runs/2026-10-08_fallacy_catalog/flagged_pro/FLAGGED_PRO.md).
7. **Topic tagging.** The male circumcision pro arguments that kept all 3 points after step 6 are each tagged with the one kind of support they rely on: medical or scientific data; ethics, rights or law; religion, culture or tradition; or other. About three in four rest on medical data. The tags are AI-tagged (4 separate model sessions), one type per sentence, so mixed sentences are forced into one type, and not blind. See the circumcision benchmark's [tags](topics/circumcision/runs/2026-10-08_fallacy_catalog/flagged_pro/topic_tags/TAGS.md).
8. **What-if checks.** The medical arguments from step 7 are tagged by whether their point rests on the HIV/STI protection claim, and (for those near a cancer keyword) on the cancer-prevention claim. About two in five rest on one of the two. A tag means "depends on the claim", not that the claim is wrong; the audit does not check either claim. The tags are AI-tagged, one tag per sentence, and not blind. See the circumcision benchmark's [what-if counts](topics/circumcision/runs/2026-10-08_fallacy_catalog/flagged_pro/cancer_dependence/CANCER_DEPENDENCE.md). Added up over all 971 pro arguments, with those premises taken as true, 38% are flagged by the audit or set aside and 62% are left ([total what-if](topics/circumcision/runs/2026-10-08_fallacy_catalog/flagged_pro/whatif_total/TOTAL_WHATIF.md)); this is conditional on the premises, the first of which contradicts the trials the articles cite.

Every finding records the date and the model that made the judgment. Nothing is presented as a human expert's ruling, and citations or quotes are never filled in from memory.

## Limitations

- All judgments are made by AI models following written steps; none is a human expert's ruling.
- A fallacy flag or `possible_issue` marks a passage worth checking. It does not show the claim is false, and an unflagged passage is not shown to be sound.
- The idea_detection checker has 13 pilot patterns; most catalog entries cannot fire yet.
- Snapshots record a page on one day; Grokipedia pages change.

## Why it's built this way

An audit only helps if people can check it. Plain steps, quoted sources and standard fallacy names let anyone repeat the check and compare results. The goal is to make AI-written reference pages more trustworthy, not to argue for a position on any topic.

## Layout

- `topics/<topic>/` holds one folder per topic, with its own README, article list and an `articles/<article>/` folder for each article's snapshots and analyses.
- `docs/` holds shared notes and images.
- `tools/` holds scripts for pulling articles and summarizing results.

## Older files

Audits made before October 2026 used substance_lens, a custom framework that has since been retired. It has been replaced by the plain approach described above: a general-purpose agent, written steps and a standard fallacy list, so each finding is easier to see and easier to trust. Circumcision and Spinoza now have current runs: [circumcision](topics/circumcision/runs/2026-10-08_fallacy_catalog/) and [Spinoza](topics/spinoza/articles/baruch-spinoza/analyses/2026-12-12/) (pass 2; pass 1 at [2026-10-15](topics/spinoza/articles/baruch-spinoza/analyses/2026-10-15/)). The older lens-era files are kept as a record and are not current findings.

## Credits

The Grok logo in the header image is a trademark of xAI, used here only for identification; this repo is not affiliated with xAI. Logo source: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Grok-feb-2025-logo.svg).
