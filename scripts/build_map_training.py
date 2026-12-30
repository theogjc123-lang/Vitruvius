"""Build training lessons whose answers contain whole, real maps.

The request and introduction of each lesson are written by hand in map_lessons_1.py and map_lessons_2.py.
This program adds the complete map, then a few facts counted from the map's own text. Nothing in a map is changed
except its line endings. The maps are read from a checkout of github.com/vinniusc/vitruvius:

    python3 scripts/build_map_training.py /path/to/vitruvius

Maps up to LONG characters go to training/maps_v1.jsonl, longer ones to training/maps_long_v1.jsonl, because a
training service may refuse, or silently cut, an example that is too long.
"""
import csv, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import map_lessons_1, map_lessons_2, map_requests  # noqa: E402

LONG = 100_000
MODES = [("REGICIDE", "Regicide"), ("KING_OT_HILL", "King of the Hill"), ("KING_OF_THE_HILL", "King of the Hill"),
         ("EMPIRE_WARS", "Empire Wars"), ("BATTLE_ROYALE", "Battle Royale"), ("DEATH_MATCH", "Death Match"),
         ("SUDDEN_DEATH", "Sudden Death"), ("CAPTURE_RELIC", "Capture the Relic"),
         ("DEFEND_WONDER", "Defend the Wonder"), ("ANTIQUITY_MODE", "Antiquity Mode")]


def read_map(path):
    raw = Path(path).read_bytes()
    for coding in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            text = raw.decode(coding)
            break
        except UnicodeDecodeError:
            pass
    return text.replace("\r\n", "\n").replace("\r", "\n")


def author(text):
    comments = " ".join(re.findall(r"/\*(.*?)\*/", text[:3000], re.S))
    found = re.search(r"\b(?:[Mm]ade by|[Aa]uthor:|[Bb]y:?)\s+(Forgotten Empires|Capture Age|Ensemble Studios"
                      r"|HenkDeSuperNerd|Zetnus|Chrazini|Gatsuca)", comments)
    return found.group(1) if found else ""


def times(n):
    return {1: "once", 2: "twice"}.get(n, f"{n} times")


def words(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def facts(text):
    """Statements that can be counted in the script itself, and so cannot be invented."""
    code = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    tokens = code.split()
    count = tokens.count
    out = []
    lands, players = count("create_land"), count("create_player_lands")
    if not lands and not players:
        if count("create_terrain"):
            out.append("**It needs a partner.** There are no land commands here. A script of this kind takes its land "
                       "from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.")
    elif lands and players:
        out.append(f"**Land.** `create_player_lands` makes the towns ({players} in the text, some perhaps in "
                   f"alternative branches), and `create_land` appears {times(lands)} for the rest.")
    elif players:
        out.append("**Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.")
    else:
        out.append(f"**Land.** It uses `create_land` alone, {times(lands)}, "
                   "and never `create_player_lands`.")
    joins = sorted({t for t in tokens if t.startswith("create_connect_")})
    if joins:
        out.append("**Connections.** The lands are joined with " + words(f"`{j}`" for j in joins) + ".")
    layers, things = count("create_terrain"), count("create_object")
    if layers or things:
        out.append(f"**Work.** The text holds {layers} `create_terrain` and {things} `create_object` "
                   f"command{'s' * (things != 1)}.")
    if count("start_random"):
        n = count("start_random")
        out.append(f"**Chance.** `start_random` is used {times(n)}, "
                   "so some choices differ from one game to the next.")
    tested = {t for a, t in zip(tokens, tokens[1:]) if a in ("if", "elseif")}
    modes = list(dict.fromkeys(name for symbol, name in MODES if symbol in tested))
    if modes:
        out.append("**Game modes.** It has branches of its own for " + words(modes) + ".")
    files = list(dict.fromkeys(b for a, b in zip(tokens, tokens[1:]) if a in ("#include_drs", "#include")
                               and b != "random_map.def"))
    if files:
        out.append(f"**Companions.** It reads {len(files)} other file{'s' * (len(files) != 1)} by `#include_drs`, "
                   + ("" if len(files) == 1 else "such as ") + f"`{files[0]}`. " + ("It belongs" if len(files) == 1 else "They belong") + " to the game, "
                   "and what they contain is not shown in this script.")
    slips = []
    if count("endif") > count("if"):
        slips.append("one `endif` more than it has `if`")
    if count("if") > count("endif"):
        slips.append("an `if` that is never closed by an `endif`")
    if count("}") > count("{"):
        slips.append("a closing brace `}` that nothing opened")
    if slips:
        out.append("**A blemish.** The file has " + words(slips) + ". I have left it as its author did, "
                   "but do not copy that into work of your own.")
    return out


CLOSINGS = [
    "Save it as a text file ending in `.rms`, and change one thing at a time.",
    "If you would alter it, tell me what, and we shall alter that and nothing else.",
    "I have shortened nothing. *Vale.*",
    "I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*",
    "Try it at two or three map sizes before you invite your friends. *Vale.*",
    "Keep the author's name at the head of any version you make from it.",
]


def build(source):
    livelier = dict(line.split(" | ", 1) for line in map_requests.REQUESTS.strip().splitlines())
    rows, sources = {"maps_v1": [], "maps_long_v1": []}, []
    for module in (map_lessons_1, map_lessons_2):
        for line in module.LESSONS.strip().splitlines():
            name, request, intro = line.split(" | ")
            request = livelier.pop(name, request)
            path = Path(source) / module.FOLDER / name
            text = read_map(path)
            assert "```" not in text, name
            who = author(text)
            credit = ""
            if who and who not in intro:
                credit = f" The file names {who} as its author."
            elif not who and not re.search(r"\bby [A-Z]", intro):
                credit = " The file does not name its author."
            pick = int(hashlib.sha256(name.encode()).hexdigest(), 16)
            answer = (f"{intro}{credit}\n\n```rms\n{text.strip(chr(10))}\n```\n\n"
                      + "\n".join("- " + f for f in facts(text)) + "\n\n" + (CLOSINGS if who else CLOSINGS[:-1])[pick % (6 if who else 5)])
            target = "maps_long_v1" if len(text) > LONG else "maps_v1"
            rows[target].append({"contents": [{"role": "user", "parts": [{"text": request}]},
                                              {"role": "model", "parts": [{"text": answer}]}]})
            sources.append([target, len(rows[target]), f"{module.FOLDER}/{name}", who, len(text),
                            hashlib.sha256(text.strip("\n").encode()).hexdigest()])
    assert not livelier, livelier
    return rows, sources


if __name__ == "__main__":
    made, listing = build(sys.argv[1])
    for name, lessons in made.items():
        with open(ROOT / "training" / f"{name}.jsonl", "w", encoding="utf-8") as out:
            out.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in lessons)
        print(name, len(lessons), "lessons", sum(len(json.dumps(x, ensure_ascii=False)) for x in lessons), "characters")
    with open(ROOT / "training" / "maps_v1_sources.csv", "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out)
        w.writerow(["file", "line", "map", "author_named_in_file", "characters", "sha256_of_map"])
        w.writerows(listing)
