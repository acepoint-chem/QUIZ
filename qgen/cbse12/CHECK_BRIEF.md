# Brief: independent checker of one PYQ chapter

Read PYQ_BRIEF.md (same folder) for the format and where the official papers are. Someone else wrote src/<module>.py. You did not; trust nothing in it.
You may edit ONLY src/<module>.py (small exact edits; keep the form). No git, no index.html, no agents, no websites.

1. Dump the built questions: `cd /home/claude/quiz/qgen/cbse12/src && python3 -c "import <module> as m,json;print(json.dumps(m.P,ensure_ascii=False,indent=1))" > /tmp/<module>.json`. First read only q / options and solve each yourself (Python for every number, every balanced equation, oxidation numbers, magnetic moments), THEN compare with answer, steps, explain, traps, and with every short answer inside `ways`. Exactly one MCQ option may be right. Reasons must be NCERT-level and really explain the fact.
2. Check `asked`: for each question search the raw papers (txt/, ocr/, ocr2/) for every listed year + series, and search for missing ones with several different words, because text extraction loses letters and symbols. Compare sets /1 /2 /3 one by one: near-identical stems can ask the opposite (most / least, soluble / insoluble).
3. Coverage: go through `python3 pshow.py <tag>` again and the raw text; list official parts of this chapter that no question or way covers, and ADD them (as a way, or as a new question).
4. Read as an average student: unclear wording, missing data, unexplained words, raw notation, a question that needs a picture or passage it does not show. Fix it.
5. Keywords: a correct answer worded differently by a student should pass; add accepted wordings with '/'. An order question must have a keyword that would be missing if the order were reversed (e.g. the full order written as '(CH3)2NH > CH3NH2' cannot be tested, so ask also for the reason).
6. Where the board's key differs from correct chemistry: the correct chemistry is the main answer and one neutral line says what the board's marking scheme accepted.
Finish with check_pyq.py = ok.

Final message (short): counts before/after; every WRONG answer or reason you corrected (one line each); how many asked entries were added / removed; new questions added; anything you could not settle; anything only Gunjan can decide. No other text.
