# The waiting room

Lessons for the run after the sixth. They do not stand in `training/`, because a notebook takes every file from there, and the sixth run is under way: if Google interrupts it, it fetches everything anew and must find the same lessons.

- `names_v1.jsonl`: 57 lessons on `#const`, `#define` and food on wolves ([to read](../reading/names_v1_01.md))
- `guide_v1.jsonl`: 790 lessons from Zetnus's *Definitive Random Map Scripting Guide* ([to read](../reading/guide_v1_01.md)): 329 on its laws (255 facts, many asked in two ways), 194 sums, 66 broken scripts with their cure, 201 wishes in plain words

When the sixth run is done: move them to `training/`, and mend the three lessons named in [the double check](../docs/audit/double_check.md).

Also to do then, found while reading the guide:

- `scripts/check_rms.py` does not know the names that `create_object_group` makes, and scolds correct scripts for them (`#const` names it does know). The sixth run is examined with it, so it waits. The Map Doctor already knows them.
- 47 lessons, mostly whole real maps, have `ai_info_map_type CUSTOM`. That name was taken out of the game in September 2026. Real maps stay as their makers wrote them; what Vitruvius writes himself should name a type that exists.
