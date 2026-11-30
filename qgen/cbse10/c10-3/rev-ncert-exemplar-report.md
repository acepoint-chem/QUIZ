# Reviewer report: NCERT + Exemplar (CBSE 10 Ch 3 Metals and Non-metals)

Inputs: ncert.json, exemplar.json, sol-ncert-exemplar.json. Outputs: rev-ncert.json, rev-exemplar.json.
Rules for official questions: none dropped, NCERT/Exemplar numbering kept, duplicate rule not applied, book chemistry and answers kept (reworded).

## Counts: NCERT (32 items: 4 MCQ, 28 written)

| Topic | Easy | Medium | Hard | Total |
|---|---|---|---|---|
| 3.1 Physical properties | 2 | 1 | 0 | 3 |
| 3.2 Chemical properties of metals | 5 | 7 | 2 | 14 |
| 3.3 How do metals and non-metals react? | 1 | 1 | 1 | 3 |
| 3.4 Occurrence of metals | 4 | 2 | 0 | 6 |
| 3.5 Corrosion | 3 | 3 | 0 | 6 |
| Total | 15 | 14 | 3 | 32 |

## Counts: Exemplar (65 items: 36 MCQ, 29 written)

| Topic | Easy | Medium | Hard | Total |
|---|---|---|---|---|
| 3.1 Physical properties | 11 | 1 | 0 | 12 |
| 3.2 Chemical properties of metals | 6 | 9 | 6 | 21 |
| 3.3 How do metals and non-metals react? | 1 | 5 | 1 | 7 |
| 3.4 Occurrence of metals | 2 | 11 | 4 | 17 |
| 3.5 Corrosion | 7 | 1 | 0 | 8 |
| Total | 27 | 27 | 11 | 65 |

## Changes (id: what and why)

- N17: stem reworded ('heated every day and washed', 'most suitable') so grease/paint are clearly unsuitable; fixed:true (all of the above); explain/note aligned
- N14: "Name metals" → "Name two metals" (solver flag)
- E11: stem now says "mainly found in the free (native) state"; explain says Cu is mostly found combined (solver flag: Cu also native); official answer Au, Ag kept
- E16: option CuCO₃ → "basic copper carbonate (CuCO₃·Cu(OH)₂)" (solver flag); explain no longer says "among the options"
- E50: periodic-table group part (b) removed from q/answer/keywords, note added to explain (out of rationalised syllabus); topic 3.1 → 3.2 (non-metal oxides are taught under chemical properties, like N26)
- E59: group part removed from q/answer/keywords, note added to explain; marks 5 → 3; level hard → medium (three balancings only, solver guess medium)
- E61: (a) now says concentrated nitric acid (solver flag)
- E63: model answer states any consistent set is accepted (Na/K/Ca; Mg; Fe/Al/Zn), keeps Na, Mg, Fe as model; keywords widened (solver flag)
- E21: explain notes the book option platinum was replaced (it also dissolves only in aqua regia); writer change kept
- N08: kept as written (needs drawing); model answer now shows the electron transfer in text with dots/crosses, e.g. Na× + ·Ö· + ×Na → 2Na⁺ + [×Ö×]²⁻ (solver flag)
- E48: no change: K₂O accepted at valency level (decision taken; solver flag noted)
- N05: result lines made compact ("–" = not tested) (solver flag: wordy)
- N18: stem says "dissolves in (reacts with) water"; explain shows CaO + H₂O → Ca(OH)₂ (solver flag)
- E65: "On heating" → "On heating in air" (sulphide gives SO₂ only in air; solver flag)
- E62: (c) model answer accepts a word description too (ionic electrode equations not in NCERT text; solver flag)
- E25: no change: white phosphorus flag is minor; "cut with a knife" + metal stays unique to Na at NCERT level
- E64: no change: cross-chapter flag (flame colour, chlor-alkali) acceptable for an official Exemplar question
- E01: stem reworded (was very close to book wording)
- E09: stem reworded (was very close to book wording)
- E14: stem reworded (was very close to book wording)
- E19: stem reworded (was very close to book wording)
- E22: stem reworded (was very close to book wording)
- E26: stem reworded (was very close to book wording)
- E28: stem reworded (was very close to book wording)
- E31: stem reworded (was very close to book wording)
- E32: stem reworded (was very close to book wording)
- E34: stem reworded (was very close to book wording)
- N15: stem reworded (was very close to book wording)
- N26: stem reworded (was very close to book wording)
- E05: fixed:true (option "Fe₂O₃ and Fe₃O₄" combines two other options)
- E07: fixed:true (has "All of these")
- E13: fixed:true (option "Ag₂S and Ag₃N" combines two other options)
- E33: fixed:true (has "All of these can be used")
- E03: fixed:true (statement-combination options in natural order)
- N06: level medium → easy (recall gas + one simple equation)
- N09: level medium → easy (1-mark recall of reason)
- N13: level hard → medium (one idea (displacement) applied repeatedly; solver medium)
- N21: level medium → easy (definition + two examples)
- N23: level medium → easy (recall of refining set-up; solver easy)
- E05: level medium → easy (recall Fe₃O₄; solver easy)
- E24: level medium → easy (recall pure metal at cathode; solver easy)
- E30: level hard → medium (one idea: configuration → metal/non-metal; solver medium)
- E36: level hard → medium (apply refining set-up once; solver medium)
- E38: level medium → easy (recall of refining set-up; solver easy)
- E39: level easy → medium (reason question, same as N28 (medium))
- E40: level easy → medium (reason question; solver medium)
- E46: level medium → hard (multi-clue identification + two equations; solver hard)
- E05: time 60 removed (pure recall)
- E30: time 60 removed (no working, solver 40 s)

## Drops

None (official questions are never dropped).

## CHECK items

None. Every solver flag has been acted on or answered above. Rewording was checked only against the question text in the input files, not against the printed books.
