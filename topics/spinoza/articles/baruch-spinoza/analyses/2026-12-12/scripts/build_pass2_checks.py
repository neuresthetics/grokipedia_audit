#!/usr/bin/env python3
"""Builds data/pass2_checks.csv: the rows re-read in pass 2 (2026-12-12).
Article text and cites are copied from data/claims.csv. Every source quote below is
checked as a verbatim substring (whitespace-normalised) of the named text; the script
fails if one is not found. Ethics = Elwes text, grokAlign 90340d1 'The Ethic.txt'
(sha256 43845011...68621). Web sources = fresh cache made 2026-12-12 (not committed).
Usage: build_pass2_checks.py ETHICS_TXT CACHE_DIR"""
import csv, re, sys, os
eth, cache = sys.argv[1], sys.argv[2]
norm = lambda s: re.sub(r"\s+", " ", s)
E = norm(open(eth, encoding="utf-8", errors="replace").read())
def ref(n): return norm(open(os.path.join(cache, f"ref{n:03d}.txt"), encoding="utf-8", errors="replace").read())
C = {r["claim_id"]: r for r in csv.DictReader(open("data/claims.csv", encoding="utf-8"))}
# (claim, group, source label, source text getter, quote, audit read, note)
R = [
("C211","offset block re-judged","[81] Wikisource E3 Def. 3 (Elwes: E3D3)",E,"By emotion I mean the modifications of the body, whereby the active power of the said body is increased or diminished, aided or constrained, and also the ideas of such modifications.","supported","E3D3 N.B. also splits emotions into activities and passions."),
("C212","offset block re-judged","[82] Wikisource E3 Preface",E,"Thus the passions of hatred, anger, envy, and so on, considered in themselves, follow from this same necessity and efficacy of nature","supported","Preface also rejects man as 'a kingdom within a kingdom'."),
("C215","offset block re-judged","[83] Wikisource E3 Prop. 9 (Elwes: E3P9 note)",E,"Desire is appetite with consciousness thereof.","supported","Same note: appetite 'is, in fact, nothing else but man's essence'."),
("C216","offset block re-judged","[84] Wikisource E3 Prop. 11 Scholium",E,"By pleasure therefore in the following propositions I shall signify a passive state wherein the mind passes to a greater perfection.","supported","Elwes 'pleasure' = Curley 'joy'."),
("C217","offset block re-judged","[84] Wikisource E3 Prop. 11 Scholium",E,"By pain I shall signify a passive state wherein the mind passes to a lesser perfection.","supported","Elwes 'pain' = Curley 'sadness'."),
("C218","offset block re-judged","[85] Wikisource E3 Prop. 13 Scholium",E,"Love is nothing else but pleasure accompanied by the idea of an external cause: Hate is nothing else but pain accompanied by the idea of an external cause.","supported",""),
("C219","offset block re-judged","[86] E3 Def. 2; [87] E3 Prop. 1",E,"In so far as it has adequate ideas it is necessarily active, and in so far as it has inadequate ideas, it is necessarily passive.","supported","E3D2 gives the adequate/partial cause split."),
("C220","offset block re-judged","[88] Wikisource E3 Prop. 59 Scholium",E,"like waves of the sea driven by contrary","partly supported","The quoted simile is in E3P59 note. 'Bondage' is the Part IV term (title and preface), not in E3P59 note."),
("C221","offset block re-judged","[89] Wikisource E3 Prop. 59",E,"Among all the emotions attributable to the mind as active, there are none which cannot be referred to pleasure or desire.","partly supported / overstated","Necessity of the passions fits the E3 Preface. 'Their force equals that of adequate ideas' is not in E3P59 and was not found in [90] (Look, PPP.pdf) on a keyword search; lead to check."),
("C222","offset block re-judged","[82] Wikisource E3 Preface",E,"I do not forget, that the illustrious Descartes, though he believed, that the mind has absolute power over its actions","partly supported","Rejection of Descartes' voluntarism is in the Preface. 'Mitigation ... by opposing affects of greater power' is E4P7, not the Preface."),
("C223","offset block re-judged","[91] Wikisource E3 Definitions of the Emotions",E,"hence, I do not include wonder among the emotions","partly supported","The list does run to XLVIII (48) definitions, but the article's first example, wonder, is one Spinoza says he does not count as an emotion; contempt (V) is added 'by the same motive'. The third example, generosity (generositas; Elwes 'highmindedness'), is not among the 48 definitions at all: it is defined in the E3P59 note. Pass 1 had this row supported vs intended."),
("C328","changed sentence","[113] caute.lautre.net, Lettre 46 (Spinoza to Leibniz, 9 Nov 1671)",113,"pour limiter l’ouverture des lentilles","partly supported","Self-check 2026-12-12: was 'supported'. Letters 45-46 (1671) and optics hold: [112] spinozaweb page is dated 1671.10.05, Ep 45, Leibniz to Spinoza; [113] is Letter 46 on lenses. The 1676 Hague visit clause is not in [112] or [113]; [114] OUP chapter returned HTTP 403, not read."),
("C364","changed sentence","[133] Facta Universitatis article (casopisi.junis.ni.ac.rs)",133,"And so, from 18 to 21 November Leibniz visited Spinoza.","partly supported","Self-check 2026-12-12: was 'supported'. Date holds; [133] also has Leibniz avoiding the 'precipice' of Spinoza's necessity via contingency. Not found in [133] or [39] (workersliberty, re-fetched readable 2026-12-12): Leibniz taking mind-body parallelism into pre-established harmony. [134] ias.edu returned HTTP 403. Old text said 4 November 1676 with no matching source in pass 1."),
("C398","changed sentence","[162] news.wisc.edu Q&A (10 Dec 2015)",162,"In 2011, a member of the Amsterdam Portuguese-Jewish congregation asked for a reconsideration of the ban","supported","[162] also: 'convened a committee of four scholars'. [163] JTA: Toledano 'said he had neither the authority nor the will to rescind the measure.'"),
("C398","changed sentence","[163] JTA (10 Dec 2015)",163,"said he had neither the authority nor the will to rescind the measure","supported",""),
("C274","carried row spot-checked (self-check)","[6] Cambridge UP book page (fresh cache)",6,"was published anonymously in 1670","partly supported","Pass 1 (vs intended) had unsupported because [6] was not reachable then. Fresh [6] gives anonymous publication in 1670; composition 1665-1669 and the printer Rieuwertsz are not in it."),
("C383","pass 1 named error, re-checked (self-check)","[148] philosophybreak.com (fresh cache)",148,"Einstein, when asked by Rabbi Herbert S. Goldstein whether he believed in God, responded:","partly supported","Pass 1 (vs intended) had supported while naming 'interview' as an error. The quote is real; [148] gives it as a reply to Rabbi Goldstein, and neither [148] nor [149] gives '1929' or an interview."),
("C173","pass 1 named error, re-checked","Elwes E2P40 note 2 (no arithmetic 2+2=4)",E,"everyone can see that the fourth proportional is six","unsupported (example misstated)","Spinoza's example is the fourth proportional of 1, 2, 3; article gives 2 + 2 = 4. Same for C177."),
("C209","pass 1 named error, re-checked","Elwes E4P18 note",E,"as virtue is nothing else but action in accordance with the laws of one's own nature","misattributed locator","Quote content is in E4P18 note (citing IV Def. 8); article cites Part IV, Proposition 37."),
]
out = []
for cid, grp, lab, src, q, read, note in R:
    text = E if src is E else ref(src)
    if norm(q) not in text: sys.exit(f"QUOTE NOT FOUND {cid}: {q}")
    out.append({"claim_id": cid, "group": grp, "article_text": C[cid]["text"], "article_cites": C[cid]["cites"], "source": lab, "source_quote_verbatim": q, "audit_read": read, "note": note})
w = csv.DictWriter(open("data/pass2_checks.csv", "w", newline="", encoding="utf-8"), fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out), "rows; all quotes found")
