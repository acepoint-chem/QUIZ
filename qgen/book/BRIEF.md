# Brief for writers: NCERT + Exemplar questions for the ACE POINT website

You write ONE set (NCERT or Exemplar) for ONE chapter. Students in CBSE Class 11/12 read these on phones. Work only in your own files:
`/home/claude/quiz/qgen/book/<ch>/ncert.py` + `figs_n.py` (NCERT writer) or `ex.py` + `figs_e.py` (Exemplar writer). Do not touch index.html, git, meta.json, lib/ or the other writer's files.

## Sources
`/home/claude/src/<ch>/ncert.pdf|.txt`, `ex.pdf|.txt` (Exemplar with its own answers at the end), and the NCERT answer lists `/home/claude/src/ans*.txt`.
The .txt has two mixed columns and loses superscripts, minus signs, tables and figures. RENDER THE PAGES (`pdftoppm -r 80 -png -f a -l b`) and READ the question pages, so that every number, exponent, charge and figure is right.

## What to write
- EVERY question in meta.json "expect", keeping the book's number: S = NCERT solved examples (g='solved'), T = NCERT intext questions (g='intext'), N = back exercises, E = Exemplar.
- REWORD every question in your own words, in simple English. Never copy book sentences. Keep the data, the numbers, the sub-parts and what is asked. Give a question everything it needs: tables, data and figures it refers to.
- Rewrite solutions fully in your own words too (NCERT solved examples as well).
- Types: solved examples, intext, exercises, short/long answer = `b.W` (written). Exemplar MCQ-I = `b.M`, MCQ-II = `b.MU`, matching = `b.MT`, assertion-reason = `b.AR`. If the book's MCQ-II has only one right option use `b.M` with a different stem ("Which one…").
- SOLVE EVERY QUESTION YOURSELF, compute numbers with Python, then compare with the book's key. Book keys have misprints. If the book is wrong or ambiguous, give the correct chemistry, change the question as little as possible, say so in one line in `explain`, and list it in your report.
- If a question uses content no longer in the current NCERT text, still write it if it can be answered with the chapter's ideas; put needed facts in the question.

## Style
- Plain, short sentences. Model answers: step by step, each step on its own line (`\n`), formula → substitution → answer with unit. Right significant figures. Say what a symbol means the first time.
- `explain` = 1-2 sentences with the key idea or trap; not a repeat of the answer. For MCQ/MU/AR/MT, `explain` has the full working (2-5 short sentences).
- `mistakes`: exactly 3 lines for the 3 wrong options in option order: why a student picks it and why it is wrong, ending "Tip: …". `traps` (MU): 1-3 short warnings.
- NEVER mention option letters or numbers, "option (ii)", "all of the above": options are shuffled. If a book option is a combination, write it out in words or pass fixed=True.
- Do not leave the right option always first; spread it. Wrong options must be clearly wrong.
- keywords = 2-6 key points checked against the student's typed answer. Format 'shown text / other wording / other wording'. Each must literally occur in your model answer (at least one alternative; check.py tests it). Short ones: '0.2 mol / 0.20 mol'. The "/" separates alternatives, so never use it inside a unit there.
- marks: 1-5 as CBSE would give. level: easy = recall/one step, medium = apply one idea or two steps, hard = multi-step.
- No LaTeX, HTML, markdown, emojis. No words like "NCERT says", "in the book".
- Simple tables inside a question: one line per row, "Name: value" pairs. More complex data: a picture.

## Notation (common.c() converts automatically)
- Type formulas plainly: H2SO4, Fe2O3, (NH4)2SO4 become subscripts. Superscripts with ^: Ca^2+, SO4^2-, 10^-3, m^3, 1s^2 2s^2, ^12C, mol^-1, s^-1, x^2, ^+. Always write units like mol L^-1, never mol/L, g mol^-1.
- sp3d2, dsp2, SN1 are handled. Other subscripts: underscore + letters/digits, e.g. K_c, E_cell, n_1, V_max, Δ_fH, t_1/2 is shown wrong: write t½. (X_abc shows as a real subscript.) Do not write K_{c}.
- A letter directly followed by a digit is subscripted (C2 → C₂). For a carbon position write C-2. For "vitamin B12" fine.
- × for multiply, → ⇌ arrows, ½ √ π Δ λ ν θ °C, – (en dash) for minus in front of numbers is fine, or "−". Write 6.022 × 10^23, never e-notation. Superscript cannot hold letters or decimals: write "e to the power –x" or use log form, or `10 to the power 0.3`.

## Code format (Python)
```python
import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-1','ncert')            # or 'exemplar'
AA,BB,CC=range(3)                  # indexes into meta.json topics
b.W('1.1',AA,'easy',2,'Question…','Model answer…',['key point / other wording'],'Key idea.',g='solved')   # solved | intext | exercise
b.W('45',BB,'medium',3,'…','…',['…'],'…',g='Short answer')            # exemplar: 'Short answer' | 'Long answer'
b.M('1',AA,'easy','Stem?',['a','b','c','d'],2,'Working…',['why a wrong. Tip: …','why b wrong. Tip: …','why d wrong. Tip: …'])   # time=120 for calculations
b.MU('20',AA,'medium','Stem? (More than one may be correct)',['a','b','c','d'],[0,2],'Working…',['trap'])
b.AR('50',AA,'medium','Assertion text.','Reason text.',0,'…',['3 lines for the other options'])   # standard 4 options; opts=[…4…] if the correct answer needs another set ("Both A and R are incorrect.")
b.MT('48',AA,'medium','Match each … with ….',['P item','Q item','R item','S item'],['item 1','item 2','item 3','item 4'],['P-2, Q-1, R-4, S-3','…','…','…'],0,'…',['…','…','…'])
```
Signature details: lib/common.py. Good examples of tone: qgen/cbse11/src/goc_ncert.py, goc_ex.py (older helper names).

## Pictures
Only when the question or the solution needs one (graph, apparatus, structure, energy diagram, orbital shapes). `img='c11-1-E12'` (question) or `aimg='c11-1-N05s'` (solution, name ends in s). REDRAW, never crop the book.
Put them in your figs file: `from fig import *` and `FIG={'c11-1-E12': rows}`. rows = list of rows; a row is a caption string or a list of S(smiles,label) structures (Kekulé SMILES), text such as '→', and H(html_or_svg,label). See qgen/cbse12/src/figs.py. For graphs write an inline <svg> (max width 360, text ≥ 13 px, font-family "DejaVu Sans,Arial") in H(). The picture must not give away the answer. Leave no text in the top right corner.
Render: `python3 lib/figs.py <ch> name…` (from qgen/book) then LOOK at each .webp (convert to png with PIL and Read it). Fix overlaps and cut text.

## Finish
From /home/claude/quiz/qgen/book: `python3 lib/check.py <ch> ncert` (or exemplar) must end with OK; look at every "look" line and fix real ones. Write the file in several parts (append), not one huge call. Final report (short): count, book errors found and what you did, anything doubtful.

## Learned while running
- `M_1V_1` shows wrongly (the subscript swallows V): write `M_1 × V_1`, or M1V1 (letter+digit is converted for M, V, P, T, K, n is not: write n_1).
- The site's List-I/List-II table handles up to 6 rows (P–U). For longer matching lists write rows as `| a | b |` lines.
- STP: say the pressure and molar volume used in the question (1 atm, 22.4 L or 1 bar, 22.7 L).
- Exemplar long-answer questions need g='Long answer' (default is Short answer). NCERT: 1000 ÷ 18 = 55.56.
- `explain` is read by a student: no notes about how YOU edited the question. Mention a book error only as "Some copies of the book print …; the correct value is …". Put edit notes in your report.
- Never round a value in one line and use more digits in the next (write 3.044, not 3.04, if 3.044 is used).
- Do not follow the book's sentence, even for simple "Calculate …" questions: change the wording and the order.
- Dot pictures: count the dots of every atom and ion (own electrons + gained) before you finish; the checker counts them.
- Render pages into your own folder /tmp/<ch>-<yourset>/, never a shared /tmp/p.
- "Some copies print …" only when you SAW the misprint on the page image; the .txt layer drops µ, minus signs and powers.
- keywords: every "/" separates alternatives, also inside "0.693/k" or "d[R]/dt". Write "0.693 ÷ k". One-letter or one-common-word alternatives ("k", "order") accept any answer: do not use them.
- Matching lists need at least 3 items on BOTH sides for the site table; add an extra item to the right side if needed.
