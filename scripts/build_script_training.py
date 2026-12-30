"""Build training/scripts_v1.jsonl: lessons whose answers are whole, real AI and XS files.

    python3 scripts/build_script_training.py /path/to/vitruvius

Nothing in a file is changed except its line endings and the blank lines at its ends. The facts under each AI are
counted from its rules. Files left out, and why, are listed in training/README.md.
"""
import csv, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_map_training import read_map as read_text, words  # noqa: E402
import script_lessons  # noqa: E402

AUTHORS = ["Bassi, edited by Lord Basse", "Lord Basse", "Anton Yashchenko"]


def author(text):
    return next((a for a in AUTHORS if a in text[:2500]), "")


def rules(text):
    bare = re.sub(r";[^\n]*", "", text)
    return [part.split("=>", 1) for part in bare.split("(defrule")[1:]]


def numbers(pattern, texts):
    return sorted({int(n) for t in texts for n in re.findall(pattern, t)})


def facts(text):
    found = rules(text)
    tests, acts = [r[0] for r in found], [r[1] for r in found]
    out = [f"**Size.** {len(found)} rules."]
    events = numbers(r"\(event-detected trigger (\d+)\)", tests)
    if events:
        out.append(f"**What your scenario must send.** It listens for event{'s' * (len(events) > 1)} {words(map(str, events))}, "
                   + ("each " if len(events) > 1 else "") + "sent by an **AI Script Goal** effect carrying that number.")
    signals = numbers(r"\(set-signal (\d+)\)", acts)
    if signals:
        out.append(f"**What it tells your scenario.** It sends signal{'s' * (len(signals) > 1)} {words(map(str, signals))}, read with the "
                   "**AI Signal** condition." + (" Signals 1, 2 and 3 report easy, moderate and hard." if signals[:3] == [1, 2, 3] else ""))
    named = numbers(r"\((?:player-resigned|players-stance|taunt-detected|cc-players-building-type-count) (\d+)", tests)
    named = sorted(set(named) | set(numbers(r"sn-(?:focus|target)-player-number (\d+)\)", acts)))
    if named:
        out.append(f"**Players named by number.** {words(map(str, named))}. Change " + ("this" if len(named) == 1 else "these")
                   + " to fit the seats in your own scenario.")
    trained = sorted({t for a in acts for t in re.findall(r"\(train ([\w-]+)\)", a)})
    if trained:
        out.append("**What it trains.** " + words(f"`{t}`" for t in trained) + ".")
    if any("(cc-add-resource" in a for a in acts):
        out.append("**It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.")
    return out


def build(source):
    rows, sources = [], []
    for kind, lessons in (("per", script_lessons.AI), ("xs", script_lessons.XS)):
        for names, request, intro, closing in lessons:
            blocks = []
            for name in names:
                text = read_text(Path(source) / name).strip("\n")
                who, short = author(text), name.rsplit("/", 1)[-1]
                assert "```" not in text.replace("// ```", ""), name
                assert who in intro, name
                fence = "````" if "```" in text else "```"
                blocks.append((f"**`{short}`**\n\n" if len(names) > 1 else "") + f"{fence}{kind}\n{text}\n{fence}")
                sources.append([len(rows) + 1, name, who, len(text), hashlib.sha256(text.encode()).hexdigest()])
            counted = facts(text) if kind == "per" and len(names) == 1 else []
            answer = "\n\n".join([intro] + blocks + (["\n".join("- " + f for f in counted)] if counted else []) + [closing])
            rows.append({"contents": [{"role": "user", "parts": [{"text": request}]}, {"role": "model", "parts": [{"text": answer}]}]})
    return rows, sources


if __name__ == "__main__":
    made, listing = build(sys.argv[1])
    with open(ROOT / "training/scripts_v1.jsonl", "w", encoding="utf-8") as out:
        out.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in made)
    with open(ROOT / "training/scripts_v1_sources.csv", "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out)
        w.writerow(["line", "script", "author_named_in_file", "characters", "sha256_of_script"])
        w.writerows(listing)
    print(len(made), "lessons,", len(listing), "files,", sum(r[3] for r in listing), "characters")
