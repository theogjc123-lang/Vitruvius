# The waiting room

Lessons for the run after the sixth. They do not stand in `training/`, because a notebook takes every file from there, and the sixth run is under way: if Google interrupts it, it fetches everything anew and must find the same lessons.

- `names_v1.jsonl`: 57 lessons on `#const`, `#define` and food on wolves ([to read](../reading/names_v1_01.md))
- `guide_v1.jsonl`: 790 lessons from Zetnus's *Definitive Random Map Scripting Guide* ([to read](../reading/guide_v1_01.md)): 329 on its laws (255 facts, many asked in two ways), 194 sums, 66 broken scripts with their cure, 201 wishes in plain words
- `xs_guide_v1.jsonl`: 970 lessons on the XS language from the [UGC Guide](https://ugc.aoe2.rocks/general/xs/) of Alian713 and Kramb ([to read](../reading/xs_guide_v1_01.md)): 135 on its laws and known bugs, 578 on all 289 functions, 68 wishes for whole scripts, 109 broken or half-C scripts with their cure, 80 on what a script prints. Every script passed `xs-check`, and every script shown as broken fails it, except one that is lawful and only reckons wrongly.
- `xs_functions.csv`, `xs_constants.csv`: the newest tables of XS (289 functions, 1,172 constants; the old ones in `knowledge/xs/` have 174 and 826)

When the sixth run is done: move them to `training/`, and mend the three lessons named in [the double check](../docs/audit/double_check.md).

Also to do then, found while reading the guide:

- `scripts/check_rms.py` does not know the names that `create_object_group` makes, and scolds correct scripts for them (`#const` names it does know). The sixth run is examined with it, so it waits. The Map Doctor already knows them.
- 47 lessons, mostly whole real maps, have `ai_info_map_type CUSTOM`. That name was taken out of the game in September 2026. Real maps stay as their makers wrote them; what Vitruvius writes himself should name a type that exists.
- Put the two new XS tables in the place of those in `knowledge/xs/`. Until then the library believes that 115 real functions, such as `xsSetUnitOwner`, do not exist, and would scold the new XS lessons.
- The exams `exam/names.jsonl`, `exam/guide.jsonl` and `exam/xs.jsonl` belong in the next notebook.
