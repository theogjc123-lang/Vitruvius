# Brief for Octavius: what Septimus showed and what was added

## Scores that mattered
- Workshop 97/116 (beat 61) and whole maps 48/84 (beat 40) → crowned as builder.
- Old exam 49/93 (regressed from 62 half-strength and prior best 67). Biggest drop: Part D 24/34 → 13/34.
- Giant maps by chapters: 25/36 untrained → 6/36 full.
- XS paper 17/49; AI scripts 21/78.
- Pattern: full-strength cut long answers short, invented names (GRASS7, xsSpawnArmy, xsSetScenarioVar, can-construct), and left chapters unfinished.

## Golden rule
`scripts/check_rms.py` now treats unfinished maps and missing `/* Vitruvio Factum */` as truncation findings that outrank every other fault. Nomad-style maps are not forced to have starting Town Centers.

## Targeted lessons added to next_class/
| File | Lessons | Targets |
|------|---------|---------|
| part_d_v1.jsonl | 8 | Complete rules and XS functions from scratch; no truncation; real names |
| giant_finish_v1.jsonl | 6 | Finish every chapter / drawing; signature at the end |
| xs_real_v1.jsonl | 8 | XS paper + invented-name refusal |
| ai_real_v1.jsonl | 6 | AI scripts paper; complete rules; real names only |

All answers in these files are closed, use only real names, and end with the signature.

## Checker notes on existing lessons
- Stamp and painted fragments produce many “misplaced” findings because they lack section headers. Expected for that style.
- Signature findings on new lessons are mostly the seal sitting outside the code fence; the rule is working.
- One real fault (land_position inside create_terrain) was fixed in part_d_v1 lesson 8.

## Next leverage
The four sharpest drops now have direct drills. Further volume on giant planning is low value; the existing training/giant_v1 and giant_v2 already hold ~380 lessons. Higher value would be more “finish the whole thing” examples if Octavius still truncates, or deeper XS/AI negative examples if invented names persist.
