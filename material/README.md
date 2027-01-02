# Raw material for lessons

Nothing here is a lesson yet, and Septimus does not read this folder.

- `growths.jsonl`: 4,399 pieces of 418 real maps that can be taken out without breaking the map, found and checked by `scripts/grow_lessons.py`. Each line names the kind of piece, its map, where it stands, and the piece itself. `used`: it is already shown in `next_class/grow_v1.jsonl`. `exam_block`: a block in it also stands somewhere in an exam, so leave it out of lessons. To look: `python3 scripts/growth_store.py`, or with a number for one piece.

The maps belong to their authors. Name the map in the `_sources.csv` of any lesson made from it.
