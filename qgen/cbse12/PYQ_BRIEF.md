# Brief: CBSE Class 12 PYQs of one chapter, clubbed by concept (ACE POINT quiz site)

Source: ONLY the official CBSE papers 2022–2026 in /home/claude/papers. No websites, no memory of other papers.
You write ONE file: /home/claude/quiz/qgen/cbse12/src/<module>.py. Edit nothing else, no git, start no agents, do not touch index.html.

## Read first
- src/sol_pyq.py: the finished model chapter. Copy its form exactly (Chap, W = written, M = MCQ; argument order: topic, level, [marks for W], asked, ways, q, …).
- src/pqlib.py (asked string: '2026:56/5,56/7 C;2025:VI;2024:VI C', years newest first; C = Compartment, VI = visually impaired paper, series S / 7 / C / 6 of compartment papers are written 56/S C, 56/7 C, 56/C C, 56/6 C), src/common.py (c() turns H2SO4, ^2+, 10^-3 into real sub/superscripts; X_abc is shown as a subscript in q, answer, explain, ways, options, traps).

## Material (/home/claude/papers; run commands from that folder)
- `python3 pshow.py <tag> 0 120 [chars]`, then 120 240 …: every distinct question PART of the chapter with year-series:setQnumber. Same part in several papers = one line. Print in pieces that fit your output limit. Tags: electro kinet dblock coord alc carb amine bio halo soln. The tag is a keyword guess: parts of other chapters are mixed in, and some of yours sit under other tags. Stems lose symbols, arrows, superscripts and drawings.
- Raw text: txt/Q*.txt, ocr/Q*.txt (scans), ocr2/Q*.txt (OCR of the rest; best when txt is garbled). File Q2026__56-4-1 = 2026 main 56/4/1; Q2025C = compartment; -B = visually impaired.
- Drawn questions: `python3 sheet.py <you>.png Q2026__56-4-1:21 Q2025__56-6-3:19` cuts question 21 / 19 out of the paper into crop/<you>.png (use your module name in the file name); Read the picture. Look at EVERY question that depends on a drawing, graph, equation or lost symbols.
- CBSE marking schemes: txt/M*.txt (English ones; lines with "0 English words" are Hindi). Check answers and numbers against them; pictures in them can be rendered with pdftoppm from pdf/M*.pdf.

## What to write
1. One question per concept. Parts that test the same idea in other words, as MCQ, assertion–reason, numerical with other data, or as one part of a long question → one entry. `asked` = every year + series that tested the idea (sets /1 /2 /3 count once). `ways` = the other forms, each one line WITH its short answer and the year in brackets.
   Not too wide either: two different skills are two questions. Typical chapter: 50–80 questions.
2. Nothing left out: every official part of the chapter ends up as a question or a way. Parts that belong to another chapter are skipped (they get done there). Out of the current syllabus (NCERT 2023 rationalised book): skip and list.
3. Wording: lightly reworded, never copied; meaning and numbers unchanged. No paper labels in the text. No names of students/people needed.
4. Answer = what a student should write for the marks: short lines, balanced equations, steps for numericals with units. Marks as in the paper. Only NCERT-level reasons. Simple English, short sentences: students read this alone.
   `keywords` = 1–6 key points checked against the student's typed answer; '/' separates accepted wordings, the first one is shown. Each must be found in your own model answer (check_pyq.py tests this).
   explain = one extra line (tip, trap or reason), different from the answer.
5. MCQ: 4 distinct options, one right, answer index 0–3 (spread the right answer over positions), explain = why + '\nKey idea: …' (a hint that does not give the answer away). Assertion–Reason papers: normally go into `ways`; if A–R is the only form, turn it into a short written question.
6. Match questions: 'List-I\nA. …\nList-II\nI. …' as in sol_pyq.py.
7. Structures: no pictures. Use names and condensed formulas a student can read (p-O2N–C6H4–CH3, CH3CH(OH)CH3). If a structure cannot be put in words, list it as left out.
8. Notation: real symbols: → × – ° Δ α. No LaTeX, no '->', no '..'. Charges with ^ (Cu^2+, SO4^2-), exponents 10^-3, E°(cell) or E°_cell, Λ°_m, t_1/2 as t₁/₂. Plain numbers after element symbols become subscripts automatically, so write 'C 2' never 'C2' for carbon number 2 (write C-2).
9. Levels: easy = recall, medium = one idea applied, hard = several steps.
10. If a marking scheme and NCERT/chemistry disagree, give the correct chemistry and say it in one line of explain; list it.

Topics: 5–8 names following the NCERT sections; put them in a list T at the top, as in sol_pyq.py. End the file with `P=S.build()`.

## Before you finish
- `cd /home/claude/quiz/qgen/cbse12/src && python3 check_pyq.py <module>` must end with ok.
- Recompute every number (questions and ways) with Python.
- Go through the full pshow list again and tick off each line: covered by which question. Then search the raw txt/ocr2 text for the chapter's main words to catch parts the tag missed.
- Check that every asked entry really appears in that paper.

## Final message (all I get; keep it short)
number of questions / repeated ones; official parts left out with paper code and reason; marking-scheme disagreements; anything Gunjan must decide. No other summary.
