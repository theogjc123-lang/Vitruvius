"""Write reading/: every lesson as an ordinary page that wraps on a phone. For people, not for training.

    python3 scripts/make_reading_copy.py

Long maps and scripts are replaced here by a note of their length; they are whole in training/*.jsonl.
"""
import json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT, PAGE, LONG = ROOT / "reading", 60_000, 3_000
TITLES = {"vitruvius_v1": "Facts: units, technologies, terrain, commands", "manners_v1": "Manners: how he treats people",
          "talk_v1": "Conversation, with nothing built", "denials_v1": "What does not exist, and what does", "costs_v1": "Prices, hit points and sums",
          "restored_v1": "Old lessons, mended", "files_v1": "File types and converters", "projects_v1": "Projects of several files",
          "techniques_v1": "Techniques", "sieges_v1": "Sieges and fortification", "erudition_v1": "Erudition: the ancients on war",
          "joined_v1": "Pieces that work together: guards, islands, prizes, whole maps",
          "variants_v1": "One map, another game: Nomad, Regicide, duel, teams", "great_v1": "Giant maps, chapter by chapter",
          "grow_v1": "For the next class: a finished map grows, piece by piece",
          "fair_v1": "Equal chances for every player, and scripts of another game", "wishes_v1": "Several wishes in a row about one map", "vague_v1": "Wishes that do not say what they want: decide, or ask one question", "tech_v1": "New technologies: data mods", "units_v1": "New units: data mods", "bonus_v1": "Civilization bonuses: data mods", "rebuilt_v1": "Whole civilizations rebuilt from one wish", "wholegame_v1": "Data mods for the whole game", "buildings_v1": "New buildings and arrows: data mods", "stamps_v1": "Shapes drawn with stamps", "painted_v1": "Pictures painted on the ground", "blast_v1": "Exploding kings, and attack numbers old and new", "modern_v1": "Modern maps by others", "hooks_v1": "How the files of a mod take hold of each other: map, XS and computer opponent", "rules_v1": "For the next class: real rules of real AIs, to read, write, change and mend",
          "brief_v1": "For the next class: a place or a battle in plain words, and the plan or the map for it",
          "tune_v1": "For the next class: small wishes about a real map, number by number", "great_v2": "For the next class: more chapters of giant maps",
          "pieces_v1": "Map pieces, and how to fit them into a map",
          "wounds_v1": "Bug and cure: real maps, broken and mended",
          "ai_guide_v1": "AI scripts: every command, the laws, mendings, and whole AIs",
          "xs_guide_v1": "The language XS: its functions, its laws, and the false friends from C", "guide_v1": "From the book of Zetnus: laws, sums, mendings and wishes", "names_v1": "Names and flags: #const, #define, and meat on wolves", "fog_v1": "The laws of the fog, after Andrés Sebastián Cortés", "library_v1": "Sums, mending, and honest answers", "mending_v1": "A first attempt with a fault, and the mended answer", "mending_v2": "A first attempt without sense, and the mended answer", "plan_v1": "The workshop: from a wish to a plan", "part_v1": "The workshop: from the plan to a part of the map", "giant_v1": "The giant workshop: lists of layouts, and drawings", "part_v2": "The giant workshop: one layout's part of a real map pack", "mending_v4": "The giant workshop: a drawing that cannot be drawn, and the mended one", "giant_v2": "Whole plans for our giant layouts, and a change of mind", "part_v3": "More parts of real maps", "whole_v1": "Whole maps of his own, complete and signed", "doctor_v1": "The map doctor: mended, explained, counted, and given a new look", "mending_v3": "The workshop: a part that breaks the plan, and the mended part", "sense_v1": "Good sense and advice", "sense_v2": "Scripts to read with sense", "maps_v1": "Whole maps", "maps_long_v1": "Whole maps, the longest", "scripts_v1": "Whole AI and XS files",
          "vitruvius_v2_filetypes": "File types, the first lessons"}


def shorten(text):
    def note(m):
        body = m[3]
        return m[0] if len(body) <= LONG else f"> *[{'Map' if m[2] == 'rms' else 'File'} of {len(body):,} characters, whole in the lesson itself.]*"
    return re.sub(r"^(`{3,})(\w*)\n(.*?)\n\1$", note, text, flags=re.S | re.M)


def page(n, talk):
    out = [f"### {n}"]
    for turn in talk:
        text = shorten(turn["parts"][0]["text"])
        if turn["role"] == "user":
            out.append("\n".join(("> " + line).rstrip() for line in ("**They ask:** " + text).split("\n")))
        else:
            out.append("**Vitruvius:** " + text)
    return "\n\n".join(out) + "\n\n---\n\n"


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    index, total = [], 0
    for f in sorted([*(ROOT / 'training').glob('*.jsonl'), *(ROOT / 'next_class').glob('*_v*.jsonl')], key=lambda f: (list(TITLES).index(f.stem) if f.stem in TITLES else 99)):
        lessons = [json.loads(l)["contents"] for l in f.read_text(encoding="utf-8").splitlines()]
        total += len(lessons)
        pages = [[]]
        for n, talk in enumerate(lessons, 1):
            text = page(n, talk)
            if pages[-1] and sum(len(t) for _, t in pages[-1]) + len(text) > PAGE:
                pages.append([])
            pages[-1].append((n, text))
        title = TITLES.get(f.stem, f.stem)
        index.append(f"\n## {title}\n\n{len(lessons):,} lessons.\n")
        for i, made in enumerate(pages, 1):
            name = f"{f.stem}_{i:02}.md"
            link = f"[Next page]({f.stem}_{i + 1:02}.md)" if i < len(pages) else "[Back to the list](README.md)"
            (OUT / name).write_text(f"# {title}, page {i} of {len(pages)}\n\n" + "".join(t for _, t in made) + link + "\n", encoding="utf-8")
            index.append(f"- [Lessons {made[0][0]} to {made[-1][0]}]({name})")
    (OUT / "README.md").write_text(f"# The lessons of Vitruvius, for reading\n\nAll {total:,} lessons, as pages that fit a phone. "
                                   "Where a map or script is long, its length is noted here and the whole of it is in the lesson.\n"
                                   + "\n".join(index) + "\n", encoding="utf-8")
    print(total, "lessons,", len(list(OUT.glob("*.md"))) - 1, "pages")
