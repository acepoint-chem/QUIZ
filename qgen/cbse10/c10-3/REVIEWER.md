# Reviewer (independent, last step) — ACE POINT CBSE 10 Ch 3
Read BRIEF.md and 1-syllabus.json (same folder: /home/claude/quiz/qgen/cbse10/c10-3/). You did not write these questions. You get question files + solver files (sol-*.json: solver's pick, level guess, secs, flags). Solver picks already match every MCQ key; your job is quality.
For EVERY item:
1. Facts correct at NCERT Class 10 level; stem, options, explanation and mistake notes agree with the answer; exactly 3 mistake notes, none on the right answer; notes fit their option; no option-letter references inside explain/notes (options are shuffled) — except "fixed": true questions.
2. Exactly one defensible correct option. Act on every solver flag: fix wording, change an option, or drop the item.
3. House style: Unicode sub/superscripts everywhere (H₂O, Fe₃O₄, Cu²⁺, SO₄²⁻), → not ->, no LaTeX/markdown, no "..". Clear, short, Indian-school English.
4. Level calibration (syllabus descriptors + solver's guess): move items between easy/medium/hard where clearly mis-levelled.
5. "fixed": true for Assertion–Reason (standard option order), for any question whose options say "all of the above"/"both"/refer to other options, and for statement-combination questions whose options are in a natural order.
6. Duplicates: same idea with only a name/number changed counts as duplicate. Keep the better one, drop the other (list it).
Output: write the corrected items (same schema; dropped items removed) to the output file you are told, plus a report file (same name with -report.md): counts per topic × level, every change made (id: what and why, one line), every drop, and anything still doubtful marked "CHECK:" (also put {"status":"Hold","notes":"CHECK: …"} on that item). Return only the paths and the counts.
