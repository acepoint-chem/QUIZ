# qgen LESSONS (ACE POINT question generator)

## Rules learned
- NCERT/Exemplar tab questions are reworded (never verbatim) and keep book numbering (paper "Exercise"/"Intext set k"/"Unit 3", qno). Practice must not repeat any book question, even reworded (53 of 248 drafts dropped for this on c10-3).
- Online answer keys for Exemplar have errors (c10-3: Q12, Q16, Q44, Q45, Q51, Q59, Q63); give writers the correct chemistry up front.
- Book items with two defensible answers: change one option minimally and say so in explain (c10-3 E21 platinum).
- Content from chapters removed in the rationalised NCERT (periodic-table group) is dropped from book questions with a note.
- Assertion–Reason, "all of the above" and natural-order statement combos get fixed:true.
- Writers tend to overuse answer index 1; options are shuffled in the app, so only fixed:true items matter.
- Gunjan wants a WRITTEN section in chapter tests (CBSE style 2/3/5 marks). App supports it since 30 Nov 2026 (Section B, 2 min per mark, self-marking; AI marking planned).

## Course settings
- cbse10 (CBSE Class 10 Chemistry): approval: ask. Topics named by NCERT section ("3.1 Physical properties"…). Chapter test = 25 MCQ (20 drawn) + 6 written (2×2, 2×3, 2×5 marks). Drive: written test rows in a separate 22-column sheet "<Chapter> – Chapter test (written)" in Chapter Tests.

## Log
- 2026-11-30 cbse10 c10-3 Metals and Non-metals: patterns per level (E/M/H): 3.1 16/16/14, 3.2 17/21/19, 3.3 11/11/11, 3.4 16/16/16, 3.5 ~16/19/17. Live: practice 40/46/36/34/39 = 195; test 25 MCQ + 6 written; NCERT 32; Exemplar 65. Solvers agreed with every MCQ key. Thin: 3.4 easy (Exemplar covers basics).
- 2026-12-14 math8 pyth (Pythagorean Theorem, new chapter, 6 topics from Gunjan's teacher notes): 15 per topic = 5 easy, 5 medium, 5 hard, 90 in all (ids pyth-P1..P90). Every numeric answer checked with Python before going live. No chapter test yet (offered). Level: rubric, no PYQ benchmark. Wrong options built from: adding legs, forgetting the square root, subtracting sides without squaring, hypotenuse mix-ups.
- 2026-12-24 cbse11 c11-8 (GOC) and c11-9 (Hydrocarbons): NCERT exercises 40 + 25, Exemplar 66 + 51 = 182 questions, all reworded, book numbering kept. Source: qgen/cbse11/src (common.py turns H2SO4 / ^2+ into real sub/superscripts; fig.py + figs.py draw structures with RDKit + Playwright into img/cbse; insert.py puts ncert + exemplar into index.html and keeps the practice questions already in the chapter). New question field `aimg:[…]` = pictures shown in the solution..
- Book misprints corrected: Exemplar 12 Q1 (key), Q59 (option), Exemplar 13 Q44 and Q47 (names), NCERT 8.14(d) (product), Exemplar 12 Q36 (second ion missing in the book).
- Pictures need about 40 px blank space on top: the "Tap to zoom" pill covers the top right corner.
- 2026-12-28 cbse12 c12-6 (Haloalkanes and Haloarenes): NCERT 31 (9 intext + 22 exercises), Exemplar 97, CBSE PYQs 92 (2017-2026), plus 14 NEET PYQs added to n16-halo (6 missing ones + 8 from 2024). Source: qgen/cbse12/src (common.py, kwalt.py = extra accepted wordings for key points, kw.py = checks that every model answer passes its own key points, figs.py, insert.py).
- CBSE PYQs are reworded; repeats across sets are ONE question with "Also asked: ...". Questions whose drawn structures could not be read in any source were left out. Paper question numbers are given only where known (qno optional).
- In keywords write SN1/SN2 (not S_N1): the key-point list does not turn _ into a subscript. Do not use a/b inside a keyword: "/" separates alternatives.
- Exemplar 10 misprints: Q82 key (iii)->(e) is not in the list (means f, SN1); Q83 key and drawings disagree; Q34 calls the transition state an intermediate.
- 2026-12-28 (Gunjan): CBSE PYQs that ask the same thing in different words are CLUBBED into one question per concept. Fields: asked:[[year,"56/3"],...] (one entry per code series; sets /1 /2 /3 of a series count once) gives the "Asked N times in CBSE" badge; ways:[...] lists the other forms in the solution. c12-6: 92 -> 49 (qgen/cbse12/src/hx_pyq_club.py; hx_pyq.py is the old unclubbed list). Do this for every CBSE chapter from the start.

- 2026-12-28 Karnataka: two new courses, kpuc2 (Karnataka 2nd PUC, 89 questions) and kcet (KCET, 106 questions), papers 2025 and 2026. Data in data/karnataka.js, built by qgen/karnataka/src/build.py (puc.py, kcet.py, figs.py, kcommon.py); index.html merges it into CHAPTERS. New question sources kbpyq and cetpyq. Test: node qgen/karnataka/screen-test.js.
- Repeated 2nd PUC questions use the asked badge (asked:[[year,"Q22"],...]).
- KCET question numbers are those of one paper code (D3 in 2026, D4 in 2025): other codes number them differently. KCET 2026 Q21 follows NCERT (MoO3), not the unofficial key.
- 2026-12-28 Karnataka 2nd PUC (kpuc2) rebuilt: 224 cards from 364 question parts of the 2019, 2020, 2022, 2024, 2025 and 2026 papers, repeats merged (one idea = one card). Content is now in qgen/kar12/src (ch01-ch11.py, kar12.py checks, figs.py -> img/kar12); qgen/karnataka/src/build.py joins it with KCET into data/karnataka.js. puc.py = the first 89-question version, kept but no longer used. Old-syllabus chapters are in kp-old. In the kbpyq menu: "Repeated questions only" and topic-wise buttons.
- asked = [[year,"Q22"],...]; ways = "year: how that paper worded it". Counts cover only the papers read. 2023 and 2021 papers not read.
- Several chats push at once: git fetch before starting AND before merging; look for an existing course for the same exam before building one.
- 2026-12-28 CBSE 12 PYQs, official papers only (Gunjan): cbse.gov.in/cbsenew/question-paper.html has 2022-2026, main + compartment. c12-1 Solutions: 69 questions. c12-6: years rechecked, 5 questions added (54). Files qgen/cbse12/src: pqlib.py, sol_pyq.py, hx_official.py, check_pyq.py, insert_pyq.py (changes only pyq + topic names; run it once per chapter, in separate commands). insert.py still holds the older c12-6 PYQs: after running it, run insert_pyq.py c12-6 hx_official.
- Keyword search misses questions whose text lost letters: a separate checker must search the raw papers and marking schemes for each chapter.
- 2026-12-28 CBSE PYQs complete for 2022-2026, official papers only: Class 12, 10 chapters (808 questions), Class 10, 4 chapters (335). Writer agent (qgen/cbse12/PYQ_BRIEF.md, Class 10 also PYQ10_NOTE.md) then a separate checker agent (CHECK_BRIEF.md) per chapter; modules in qgen/cbse12/src/*_pyq.py, hx_official.py; put in with insert_pyq.py <cid> <module>, one chapter per command.
- PYQ sheet shows topic-wise and repeated-only choices when every question of the list has `asked`.
- Key-point check (kwCheck/normTxt): bond dash and hyphen are the same; charges keep their minus; ethanol is not ethanal; "A < B < C" typed exactly reversed is not accepted. After any change run it over ALL written questions against their own model answers (0 may get worse).
- 2026-12-28 NCERT + Exemplar for ALL CBSE 11 and 12 chapters (19 chapters; 953 NCERT + 1,184 Exemplar live). Pipeline: qgen/book (BRIEF.md, CHECKER.md, lib/round.sh = fixes, check, insert, display test on 4 screens, push, Drive xlsx). One folder per chapter with ncert.py, ex.py, figs, fixes.json. NCERT solved examples have paper "Solved example"; the homework picker takes S1.1 / I1.1 / 1.1. Re-running insert.py must change nothing.
- Key points: single letters and loose words are dropped; words with a digit must match exactly. The matcher ignores Greek letters (α, β) and accepts some wrong orders.
