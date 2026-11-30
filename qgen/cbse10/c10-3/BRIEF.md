# Shared brief for every writer (ACE POINT, CBSE Class 10 Chemistry, Ch 3 Metals and Non-metals)
Read /home/claude/quiz/qgen/cbse10/c10-3/1-syllabus.json first (level, topics, in/out of scope, misconceptions).
Topic names (use EXACTLY): "3.1 Physical properties", "3.2 Chemical properties of metals", "3.3 How do metals and non-metals react?", "3.4 Occurrence of metals", "3.5 Corrosion".

HOUSE STYLE (strict)
- Plain text, Unicode only. No LaTeX, no markdown, no HTML. Subscripts/superscripts always: H₂O, Fe₃O₄, Al₂O₃, Na⁺, Cl⁻, O²⁻, Mg²⁺, SO₄²⁻, Cu²⁺ + 2e⁻ → Cu. Arrows →, never ->. × for multiply. Electron configurations as 2,8,1.
- Indian school English, short clear sentences, CBSE Class 10 level. Only NCERT-level facts (see syllabus). Check every fact.
- MCQ: exactly 4 options, one correct, all different, no "all/none of the above" (exception: an official NCERT/Exemplar question that has such an option keeps it). Wrong options from real misconceptions. Don't make the correct option the longest one by habit; vary its position.
- Do not refer to option letters inside the explanation or notes (options get shuffled). Refer to the option's content.
- Statement-combination MCQs ("(i) and (iii)") are fine; then write statements on separate lines in q: "...\n(i) ...\n(ii) ...".
- explain: 2–4 sentences, says why the right answer is right (show equation/working where relevant).
- mistakes: object keyed by the index (as string "0".."3") of EACH WRONG option only (exactly 3 keys), each "one line on why a student picks it / why wrong. Tip: …".
- time: add "time":60 only for questions needing working (equations, formula building, multi-clue identification); else omit (45 s default).
- Written questions: {"type":"written", "q", "answer": model answer as a teacher expects (equations included, numbered points for 3/5 markers), "marks": 1|2|3|5, "keywords": ["a / b", ...] 3–6 groups, "explain": one or two lines on the key idea}.

JSON OUTPUT: a JSON array written with Python json.dump(ensure_ascii=False, indent=1) to the file you are told. Validate it loads, count items, and confirm every MCQ has 4 distinct options, answer 0–3, 3 mistake keys not including the answer.
Return to the caller only: file path, counts (per level / type), and any doubts (one line each). Do not paste the questions back.
