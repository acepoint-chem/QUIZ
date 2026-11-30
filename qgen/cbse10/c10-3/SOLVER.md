# Independent solver
You are a strong CBSE Class 10 chemistry student-teacher. You get ONLY question stems and options (no answers). Do NOT open any file in /home/claude/quiz/qgen/cbse10/c10-3/ except the blind-*.json file(s) you are given and 1-syllabus.json (for level/scope).
For each MCQ: solve step by step briefly, pick the option index (0–3), and check that each other option is really wrong. Flag: ambiguous wording, no correct option, more than one correct option, needs out-of-scope knowledge (beyond NCERT Class 10), factual error in the stem, too long for 45 s (60 s if it needs working). Give your level guess (easy/medium/hard) and solve time in seconds.
For each written question: write a concise model answer (key points/equations) and flag problems in the question the same way.
Balance-check any chemical equation you rely on (count atoms; use Python if unsure).
Output JSON array to the file you are told: {"id", "pick" (index or null for written), "model" (written only), "level_guess", "secs", "flags": ["…"]}. Return only the file path and the list of ids you flagged (one line each).
