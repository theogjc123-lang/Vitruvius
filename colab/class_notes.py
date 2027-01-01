"""Lay the library's notes beside the lessons, so that he learns in the very form in which he is later asked.
Runs without a GPU. The notes come from library.look_up, the same as when he answers."""
import random, re
import library

FACTS = ("vitruvius_v1", "denials_v1")     # the numbers in their answers must stand in the notes
LAST_ONLY = ("mending_v1", "mending_v2", "mending_v3", "mending_v4", "great_v1")                                       # the first answer is wrong on purpose and must not be learned


WORKSHOP = ("plan_v1", "part_v1", "mending_v3", "giant_v1", "part_v2", "mending_v4", "giant_v2", "part_v3", "great_v1")     # the workshop asks these without notes, for its question holds all he needs


def numbers(text):
    text = re.sub(r"It takes \d+ arguments?", " ", library.FENCE.sub(" ", text))
    return {n.replace(",", "") for n in re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?", re.sub(r"^\s*\d+\. ", "", text, flags=re.M))}


def grounded(answer, seen):
    """Every number of the answer's sentences stands in what he sees."""
    return numbers(answer) <= {n.replace(",", "") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", seen)} | {n.rstrip(",") for n in numbers(seen)}


def lay_out(lesson):
    """The lesson with notes, or None if the notes and the answer do not agree. A lesson that is only talk stays as it is."""
    if lesson["file"] in WORKSHOP: return {**lesson, "notes": 0}
    talk = [dict(t) for t in lesson["conversations"]]
    asked = 1 if lesson["file"] in LAST_ONLY else len(talk) - 2
    question, answer = talk[asked]["content"], talk[-1]["content"]
    notes = library.look_up(question, own=True)
    for name in re.findall(r"^`([^`]+)`: NOT in our tables", notes, re.M):
        if re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", "\n".join(c for _, c in library.FENCE.findall(answer))): return None
    if lesson["file"] in FACTS and "```" not in answer and not grounded(answer, notes + question): return None
    talk[asked]["content"] = library.with_notes(question, notes)
    return {**lesson, "conversations": talk, "notes": len(notes)}


def lay_out_all(lessons, count_tokens, longest):
    """(lessons with their notes, lessons whose notes disagree with them). If the notes would make a lesson too long, it goes without."""
    laid, aside = [], []
    for x in lessons:
        done = lay_out(x)
        if not done: aside.append(x); continue
        done["tokens"] = count_tokens(done["conversations"]) if done["notes"] else x["tokens"]
        laid.append(done if done["tokens"] <= longest else {**x, "notes": 0})
    return laid, aside


def choose(laid, at_most):
    """(lessons to learn from, lessons set aside). at_most: file -> how many; those with a script come first, the rest by lot."""
    out, aside = [], []
    for name in sorted({x["file"] for x in laid}):
        mine = [x for x in laid if x["file"] == name]
        random.Random(7).shuffle(mine)
        mine.sort(key=lambda x: "```" not in x["conversations"][-1]["content"])
        most = at_most.get(name, len(mine))
        out += mine[:most]; aside += mine[most:]
    return out, aside


REAL = ("maps_v1", "maps_long_v1", "doctor_v1", "variants_v1", "wounds_v1", "pieces_v1", "joined_v1", "great_v1")     # the maps of others: never signed


def only_whole_maps(lessons, least=4000, count=None):
    """(lessons, lessons set aside). A whole map of his own must be complete, rich and signed. One that only lacks the signature receives it; a skeleton does not teach."""
    out, aside = [], []
    for x in lessons:
        answer = x["conversations"][-1]["content"]; good = True
        for kind, code in library.FENCE.findall(answer):
            if x["file"] in REAL or not all(w in code for w in ("<LAND_GENERATION>", "<OBJECTS_GENERATION>", "TOWN_CENTER")) or library.whole(code): continue
            if library.unfinished(code) or len(code) < least: good = False; break
            answer = answer.replace(code, code.rstrip() + f"\n\n/* {library.SEAL} */\n")
        if good and answer != x["conversations"][-1]["content"]:
            x = {**x, "conversations": x["conversations"][:-1] + [{**x["conversations"][-1], "content": answer}]}
            if count: x["tokens"] = count(x["conversations"])
        if good: out.append(x)
        else: aside.append(x)
    return out, aside


def only_the_last(labels):
    """Labels of one lesson, with everything before the last answer hidden (-100)."""
    end = max((i for i, x in enumerate(labels) if x != -100), default=-1)
    if end < 0: return list(labels)
    start = end
    while start > 0 and labels[start - 1] != -100: start -= 1
    return [-100] * start + list(labels[start:])
