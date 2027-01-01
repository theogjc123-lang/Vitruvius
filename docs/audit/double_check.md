# The double check of 1 January 2027

Our lessons and tools, held against the raw files in this repository and the sources named by its owner, not against our own tables.

| What | Against | Result |
|---|---|---|
| 397 object and technology numbers | `Reference/units_buildings_techs.json`, adex, airef | every number points at the right thing |
| 238 whole maps quoted in lessons | `rms/` | identical (spaces aside) |
| 27 script lessons | `per/`, `xs/`, `Tools/`, and for two of them the earlier repository | 26 quote whole files, identical; 1 quotes a part of a real file |
| 50,539 map-script words in answers | 700 real scripts, both older guides, Zetnus's guide | none invented |
| 555 lessons on AI commands and strategic numbers | airef as of 31 December 2026 | 552 agree, **3 wrong** (below) |
| 137 lessons on map commands | 667 real maps | 118 agree at once; 14 read by eye, no fault found; 5 are used in none of the maps and rest on the guide alone |
| 75 sums of prices | reckoned again | all right |
| prices and hit points | aoe2techtree | the lessons follow the newer copy; 51 entries have changed since the copy in `Reference/` |
| 98 names we say do not exist | all of the above | none of them exists |

## Done before the seventh run

1. `training/vitruvius_v1.jsonl`, lines 452, 453, 454 and `knowledge/ai/commands.csv`: `set-author-email`, `set-author-name` and `set-author-version` each take **one String**. We teach "no parameters". airef added this on 31 December 2026, after we had read it.
2. `knowledge/ai/commands.csv`: two commands are missing, `skybox-clear-signal` (`SignalId`) and `skybox-set-name-mode` (`Option`).
3. Give the next run `training/names_v1.jsonl` and its exam `exam/names.jsonl` (`scripts/names_lessons.py`).

## The converter against the studio's own conversions

32 maps in `rms/` stand there both in an old and in a DE version.

- **Corrected:** gold, stone and berries now stay 2 tiles from cliffs, not 3. In `rms/misc` 2 is the commonest (46 gold blocks against 33).
- **Hills:** the guide says the two scale words were inverted for hills before DE, and Zetnus's own maps (`ZN@Frontier`, `ZN@Mesas`, `ZN@BF_Rivers_LR`) change them over exactly as we do. But the official DE versions of Crater Lake and Gold Rush keep the old words. So the rule is well founded, yet not seen in the game by us.
- **Round distances:** the guide advises `set_circular_placement`. The official maps mostly use `find_closest` for gold (93 of 115 blocks) and seldom the circle. Ours is the guide's way, not the studio's.

## Found while putting the seventh run in order

- `training/denials_v1.jsonl` said that `xsSendChat`, `xsPlaySound` and `xsSetUnitOwner` do not exist. They do: our old table of XS had 174 functions, the new one has 289. The three lessons were replaced by names that are truly invented, and every other denial was held against the new tables.
