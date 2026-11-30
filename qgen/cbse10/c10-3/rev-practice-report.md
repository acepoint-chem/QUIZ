# Review report — ACE POINT CBSE 10 Ch 3 practice MCQs (rev-practice.json)

Input: q-1 … q-5.json (248 MCQs). Output: 195 MCQs kept, 53 dropped, 0 on Hold. Solver flags were all acted on. NCERT (ncert.json) and Exemplar (exemplar.json) were read only to check for repeats.

## Counts (topic × level)

| Topic | Easy | Medium | Hard | Total |
|---|---|---|---|---|
| 3.1 Physical properties | 13 | 13 | 14 | 40 |
| 3.2 Chemical properties of metals | 16 | 15 | 15 | 46 |
| 3.3 How do metals and non-metals react? | 10 | 12 | 14 | 36 |
| 3.4 Occurrence of metals | 8 | 14 | 12 | 34 |
| 3.5 Corrosion | 9 | 15 | 15 | 39 |
| **All** | 56 | 69 | 70 | 195 |

Before review: 3.1 = 46, 3.2 = 57, 3.3 = 45, 3.4 = 48, 3.5 = 52 (248 in all).

## Changes (id: what and why)

- c10-3-P1-34: reworded A and R; key stays "both true, R not the explanation"; explanation now says why lustre cannot explain non-metal nature
- c10-3-P1-46: checked: gallium distractor reads "Metals are solids at room temperature – gallium", so the trap is fair; no change
- c10-3-P2-20: removed the "______" blank (renders as markdown); stem now asks for X
- c10-3-P2-26: solver flag (Al vs Zn rate): stem now asks for the expected order (reactivity series), the NCERT basis
- c10-3-P2-56: rewritten so the key no longer claims Mg gives the largest rise per gram; now tests that all four tubes warm up because metal + acid reactions are exothermic; hard→medium
- c10-3-P3-20: sulphide ion was written "P²⁻" (element letter P clashes with phosphorus); element renamed X and explanation now names the sulphide ion S²⁻
- c10-3-P3-23: stem now gives the NCERT melting points (NaCl 1074 K, CaCl₂ 1045 K, MgCl₂ 981 K, MgO 2900 K); turned into a data-interpretation item (strongest attraction in MgO) so it needs no recall of the table
- c10-3-P3-31: A now states the NCERT value (about 2900 K) so no table recall is needed; key unchanged
- c10-3-P4-01: replaced out-of-syllabus distractor "Flux" with "Anode mud"
- c10-3-P4-17: corrected an unclear mistake note ("above aluminium-level reactivity")
- c10-3-P4-18: replaced option "ZnS + 2O₂ → ZnSO₄" (also balanced) with an unbalanced roasting equation, so only one option is balanced
- c10-3-P4-23: removed "___" blanks (markdown); stem now lists the order of coefficients
- c10-3-P4-33: removed "white" so the item does not rely on the colour of ZnO; still solvable from SO₂ + coke + steam clues
- c10-3-P4-48: "statement is correct" → "statements are correct" (answer has three statements)
- c10-3-P5-36: checked galvanising A–R: R reads "Zinc is less reactive than iron", which is false, so key "A true, R false" is right; explanation says zinc is more reactive than iron (true); no change
- c10-3-P5-37: R now states the mixture-vs-compound test in full (variable vs fixed composition), so "R explains A" is unarguable
- c10-3-P5-42: kept NCERT word "welding", added "(soldering)"
- c10-3-P5-35: shortened the key option (it was much the longest); medium→easy (recall; solver easy)
- c10-3-P1-22: level medium→easy: single-property use; solver easy
- c10-3-P2-54: level hard→medium: predict one displacement (Pb + CuSO₄); solver medium
- c10-3-P2-55: level hard→medium: predict one displacement from oxide; solver medium
- c10-3-P2-57: level hard→medium: complete two equations of one amphoteric oxide; solver medium
- c10-3-P3-35: level hard→medium: spot one wrong ion configuration; solver medium
- c10-3-P3-45: level hard→medium: one idea (dissolved ions conduct); solver medium
- c10-3-P4-41: level hard→medium: write electrode reactions, one idea; solver medium
- c10-3-P4-45: level hard→medium: predict displacement from the series; solver medium
- c10-3-P5-17: level medium→hard: activity interpretation across three tubes; solver hard
- c10-3-P5-45: level hard→medium: three one-step identifications; solver medium
- c10-3-P5-48: level hard→medium: straight matching of alloy uses; solver medium
- c10-3-P5-49: level hard→medium: straight matching of prevention methods; solver medium
- c10-3-P1-45: "fixed": true (options (i)–(iv) in natural order)
- "fixed": true added to all 25 Assertion–Reason items (standard CBSE option order; option punctuation normalised) and to P1-45. No item has options that refer to other options. Statement-combination options are not in a natural order, so they stay shuffleable.
- Ordering: topic, then easy → medium → hard; original ids kept.

## Drops (id: why)

- c10-3-P1-05: repeats Exemplar E52 (name one metal and one non-metal liquid at room temperature) as an MCQ
- c10-3-P1-06: repeats Exemplar E19 (iodine = lustrous non-metal); the idea stays in P1-26/P1-34/P1-40
- c10-3-P1-10: repeats Exemplar E51 / NCERT N01(iv) (poor heat conductors Pb, Hg); kept the kettle context P1-28
- c10-3-P1-12: near-duplicate of P1-18 (gallium melts on palm); kept the data version P1-18
- c10-3-P1-20: repeats Exemplar E32 (graphite is the conducting non-metal; same distractors diamond/sulphur)
- c10-3-P1-23: duplicate of P1-01 (sandpaper shows lustre) and cross-topic duplicate of P2-35 (sandpaper on Mg ribbon)
- c10-3-P2-12: repeats Exemplar E08 (aqua regia composition 3:1); idea stays in P2-49(i)
- c10-3-P2-19: duplicate of P2-57 (Al₂O₃ + NaOH → NaAlO₂; P2-57 covers both acid and base)
- c10-3-P2-22: repeats Exemplar E06(iv) (calcium floats because H₂ bubbles stick)
- c10-3-P2-23: repeats NCERT N04(i) / Exemplar E05 (iron + steam → Fe₃O₄ equation); trap kept in A–R P2-45
- c10-3-P2-25: name-swap of NCERT N04(ii) (K/Ca + water equation → Na + water)
- c10-3-P2-27: name-swap of NCERT N06(b) (iron + dilute H₂SO₄ → iron + dilute HCl)
- c10-3-P2-28: repeats Exemplar E40 (why HNO₃ gives no H₂); idea kept as A–R P2-43
- c10-3-P2-29: repeats Exemplar E07 (only Mg/Mn give H₂ with very dilute HNO₃); idea kept in P2-49(iii)
- c10-3-P2-30: repeats Exemplar E21 (metal dissolves only in 3:1 conc. HCl/HNO₃; Pt for Au)
- c10-3-P2-31: repeats NCERT N16 (in which pair will displacement take place)
- c10-3-P2-38: duplicate of P2-17 (Al oxide layer protects) and repeats NCERT N27(c)
- c10-3-P3-07: repeats NCERT N09 (why ionic compounds have high melting points); idea kept in P3-29/P3-31
- c10-3-P3-09: repeats Exemplar E10 / E61(c) (NaCl does not conduct as a solid)
- c10-3-P3-10: repeats Exemplar E09 (ionic vs HCl/CCl₄)
- c10-3-P3-13: duplicate of P3-25 (solution conducts because ions move; P3-25 has the better salt-vs-sugar context)
- c10-3-P3-17: repeats Exemplar E48(a) (formula of Mg + N₂ compound); Mg₃N₂ kept as electron count P3-43
- c10-3-P3-18: repeats Exemplar E48(b) (formula of Li + O₂ compound)
- c10-3-P3-22: cross-topic duplicate of P4-25 (molten salt conducts because ions become free); kept the electrolysis context in 3.4
- c10-3-P3-26: name-swap of NCERT N08(iii) (ions in MgO/Na₂O → CaO); ion naming kept in P3-14
- c10-3-P3-27: name-swap of NCERT N08(ii) (electron transfer in Na₂O → K₂O)
- c10-3-P4-02: repeats NCERT N10(ii) (definition of ore); idea kept in P4-47
- c10-3-P4-03: repeats NCERT N11 / Exemplar E11 (metals found free)
- c10-3-P4-08: repeats Exemplar E49(a) (heating ZnCO₃ → CO₂); calcination kept in P4-07/P4-19
- c10-3-P4-09: duplicate of P4-22 (ZnO + C: carbon reduces / is oxidised)
- c10-3-P4-10: repeats Exemplar E41 (compound reacted with Al to join railway tracks); thermite kept in P4-32/P4-39
- c10-3-P4-11: repeats Exemplar E18 (metals got by electrolysis of molten chlorides); idea kept in P4-42
- c10-3-P4-13: repeats NCERT N23(a) (impure metal is the anode)
- c10-3-P4-15: repeats Exemplar E12 (which metals are refined electrolytically)
- c10-3-P4-20: repeats Exemplar E47 / E60(a) (two-step extraction of Hg from HgS)
- c10-3-P4-21: repeats Exemplar E49(b) / E62(b) (heating Cu₂O with Cu₂S → 6Cu + SO₂); kept as redox P4-44
- c10-3-P4-24: name-swap of Exemplar E61(b) (carbon cannot reduce oxides of Na/Mg → Al); idea kept as A–R P4-35
- c10-3-P4-29: repeats NCERT N28 / Exemplar E39 (why ores are converted into oxides)
- c10-3-P4-34: repeats Exemplar E65 / E55 (zinc from sulphide ore via SO₂ and carbonate ore via CO₂)
- c10-3-P4-46: name-swap of Exemplar E36 (correct electrolytic refining set-up, Cu → Zn)
- c10-3-P5-01: repeats Exemplar E13 (black coating on silver = Ag₂S); idea kept in P5-29/P5-41
- c10-3-P5-02: repeats Exemplar E16 (green coating on copper); idea kept in P5-30/P5-33
- c10-3-P5-04: repeats Exemplar E14 (galvanisation = zinc coating), near-identical stem
- c10-3-P5-05: name-swap of Exemplar E22 (an alloy is a homogeneous mixture → brass); idea kept as A–R P5-37
- c10-3-P5-06: repeats Exemplar E28 (alloy containing mercury = amalgam); idea kept in P5-44(ii)
- c10-3-P5-08: duplicate of P5-07 (brass → bronze name swap); bronze kept in P5-44/P5-52
- c10-3-P5-09: repeats Exemplar E45 (constituents of solder)
- c10-3-P5-10: repeats Exemplar E15 (stainless steel = Fe + Ni + Cr)
- c10-3-P5-24: repeats Exemplar E45 (property of solder useful for joining wires); idea kept as A–R P5-42
- c10-3-P5-25: duplicate of P5-38 (copper not brass/bronze for wiring: alloys conduct less)
- c10-3-P5-26: duplicate of P5-40 (24-carat gold too soft for ornaments)
- c10-3-P5-27: carat arithmetic: keep only one, at hard; kept P5-47 (22-carat ring)
- c10-3-P5-34: cross-topic duplicate of P2-16 (anodising = thick oxide layer on Al)

## Notes on the points raised

- P1-12 vs P1-18: dropped P1-12 and kept P1-18 (the data version). The gallium A–R item P1-35 is a different format and stays.
- P1-34: the key stays "both true, but R does not explain A". The wording and explanation are now explicit.
- P1-46: kept. The option itself says "Metals are solids at room temperature – gallium".
- P3-23: kept. The stem now gives the NCERT values and the item tests reading them (MgO has the strongest attraction between ions). P3-31 now states "about 2900 K" too.
- Sulphide ion: every item was checked. The only "P²⁻" was in P3-20; it is now fixed and the explanation gives S²⁻. P3-34 already used Y²⁻ and Na₂S correctly.
- P4-18: the option "ZnS + 2O₂ → ZnSO₄" was replaced. Note: this item is still close to Exemplar E55(a) (roasting equation for ZnS). It was kept because you asked for it to be fixed, not dropped.
- P4-33: "white" was removed from the stem.
- P5 galvanising A–R (P5-36): R says zinc is "less" reactive, which is false, so the key "A true, R false" is correct. The explanation correctly says zinc is more reactive. No change was needed.
- P5 carat arithmetic: kept P5-47 (22-carat ring, hard) and dropped P5-27 (18-carat 75%).
- P5-37 and P5-42: done as asked.
- P2-56: rewritten so that all four tubes warm up (exothermic). It no longer claims Mg gives the largest rise per gram.
- P2 Pb + CuSO₄ (P2-54) and Mg + CuO (P2-55): kept as you said. P2-55 overlaps NCERT N13 combination (6) and was kept on your instruction.
- Cross-topic duplicates found and settled: P1-23/P2-35 (sandpaper on Mg ribbon), P3-22/P4-25 (molten salt conducts), P2-16/P5-34 (anodising). No reactivity-series question is repeated between 3.2 and 3.4: P2-37, P2-55 and P4-45 test different pairs and ideas.

## CHECK

None. No item needed Hold.
