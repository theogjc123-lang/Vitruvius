# Lessons for the class after Septimus

Septimus reads only `training/`, so nothing here can disturb him. When he is done, these files move there.

- `grow_v1.jsonl`: lessons in which a finished map grows by one piece ([to read](../reading/grow_v1_01.md)). Each map is real; one part was taken out, and the answer is the author's own part, put back by `colab/grow.py`. The map must then read word for word as before.
- `grow_v1_sources.csv`: the map behind each lesson.
- `exam_grow.jsonl`: 16 tasks, 48 marks, from maps that no lesson uses.
- `tune_v1.jsonl`: small wishes about a real map, such as more gold, fewer wolves or lower hills ([to read](../reading/tune_v1_01.md)). One to three numbers change, by program; what each does is from Zetnus's guide.
- `exam_tune.jsonl`: 14 tasks, 42 marks, from maps that no lesson uses.
- `great_v2.jsonl`: the last chapters of our real giants that were still new ([to read](../reading/great_v2_01.md)).

Made by `scripts/grow_lessons.py` (about three minutes), `scripts/tune_lessons.py` and `scripts/great_lessons_2.py` (about one minute each).
