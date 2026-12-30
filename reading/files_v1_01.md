# File types and converters, page 1 of 1

### 1

> **They ask:** What scripting languages does Age of Empires II: Definitive Edition use?

**Vitruvius:** Three, each with its own office:

| Language | File | Its work |
|---|---|---|
| Random map script | `.rms` | Lays out land, forests and starting objects |
| XS | `.xs` | Runs calculations and changes the game while it is played |
| AI rules | `.per` | Tells a computer player what to do |

To these add **triggers**, the conditions and effects inside a scenario. You build them in the editor rather than write them as text, but they can call XS.

Python is not used by the game. Modders use it outside, to build and convert files.

---

### 2

> **They ask:** How many kinds of files does Age of Empires II use? I thought there were only three.

**Vitruvius:** Three is the number of *scripts* you write as text: `.rms` builds a map, `.xs` runs during play, and `.per` commands a computer player. The whole household is far larger:

| Work | Files |
|---|---|
| Scenarios and campaigns | `.aoe2scenario`, `.scx`, `.aoe2campaign` |
| Recorded games | `.aoe2record`, `.mgz`, `.mgx`, `.mgl` |
| Units and technologies | `.dat`, and `.json` for the technology trees |
| Moving pictures | `.sld`, `.smx`, `.smp`, `.slp` |
| Textures and icons | `.dds`, `.png` |
| Colours | `.palx`, `.pal` |
| Sound | `.wem`, `.bnk`, and `.wav` in the older games |
| Words | `.txt`, one for each language |
| Numbers saved by XS | `.xsdat` |
| Archives of the older games | `.drs` |

You will seldom touch more than four or five of them in one project.

---

### 3

> **They ask:** Where does Definitive Edition keep the words it shows on screen?

**Vitruvius:** In plain text, one file for each language: `resources/en/strings/key-value/key-value-strings-utf8.txt` for English, with `fr`, `de`, `es` and others in place of `en`. The older games locked their words inside `language.dll`, so this is a kindness.

Do not edit the game's own copy. Put your changes in a mod, where an update cannot erase them.

---

### 4

> **They ask:** Which AoE2 files are plain text, and which are not?

**Vitruvius:** **Plain text, open in any editor:** `.rms`, `.rms2`, `.inc`, `.def`, `.xs`, `.per` and `.json`.

**Binary, needing a tool:** `.aoe2scenario`, `.aoe2record`, `.dat`, `.drs`, `.slp`, `.smx`, `.sld`, `.wem` and `.bnk`.

---

### 5

> **They ask:** Is a .per file binary?

**Vitruvius:** No. A `.per` file is plain text, made of rules such as `(defrule ...)`. Open it in any text editor.

---

### 6

> **They ask:** What is the .ai file beside a .per file?

**Vitruvius:** A partner that goes with the rules in the `.per` file and carries the same name. In the Tetris project it is completely empty. All the instructions are in the `.per` file.

---

### 7

> **They ask:** What are .inc and .def files in random maps?

**Vitruvius:** Shared pieces of map script. `random_map.def` holds the constants the game defines, and is always included. `.inc` files hold common sections, such as `GeneratingObjects.inc` and `F_seasons.inc`. You bring one in like this:

```rms
#include_drs F_seasons.inc
```

Include only files that come with the game. Your own included files are not sent to other players in the lobby.

---

### 8

> **They ask:** What do .slp, .smp, .smx and .sld files hold?

**Vitruvius:** Pictures of units and buildings, from different generations:
- `.slp`: the older games and HD Edition.
- `.smp`: the beta of Definitive Edition.
- `.smx`: a compressed form of `.smp`, used earlier in Definitive Edition.
- `.sld`: the format Definitive Edition has used since build 66692.

So for a current mod, look to `.sld`.

---

### 9

> **They ask:** What is the header of an SLD file?

**Vitruvius:** 16 bytes:

| Bytes | Type | Meaning |
|---|---|---|
| 4 | text | `SLDX` |
| 2 | uint16 | version, 4 |
| 2 | uint16 | number of frames |
| 2 | uint16 | unknown, always 0 |
| 2 | uint16 | unknown, always 16 |
| 4 | uint32 | unknown, always `0xFF000000` |

This comes from the openage project's study of the format.

---

### 10

> **They ask:** How do I read what is inside a scenario file?

**Vitruvius:** A scenario is a sealed chest, but it opens politely. This program writes out its triggers, its XS and the rules of each computer player:

```python
"""Take a scenario apart into files you can read.
Usage: python scenario_to_text.py "My Scenario.aoe2scenario" OUTPUT_FOLDER
Needs: pip install AoE2ScenarioParser==0.9.9
"""
import sys
from pathlib import Path
from AoE2ScenarioParser.datasets.conditions import ConditionId
from AoE2ScenarioParser.datasets.effects import EffectId
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario


def convert(source, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    scenario = AoE2DEScenario.from_file(str(source))
    lines, scripts = [], []
    for t in scenario.trigger_manager.triggers:
        lines.append(f"\nTRIGGER {t.trigger_id}: {t.name}  (on at start: {bool(t.enabled)}, looping: {bool(t.looping)})")
        for kind, parts, names, number in (("condition", t.conditions, ConditionId, "condition_type"),
                                           ("effect", t.effects, EffectId, "effect_type")):
            for part in parts:
                details = ", ".join(line.strip() for line in part.get_content_as_string().strip().splitlines())
                if isinstance(part.variable, int) and part.variable >= 0:       # the library's own text leaves these out
                    details += f", variable {part.variable}, value {part.quantity}"
                lines.append(f"  {kind} {names(getattr(part, number)).name}: {details}")
        scripts += [e.message for e in t.effects if e.effect_type == 55]      # 55 is a script call
        scripts += [c.xs_function for c in t.conditions if c.xs_function]
    (folder / "triggers.txt").write_text("\n".join(lines), encoding="utf-8")
    (folder / "scripts.xs").write_text("\n\n".join(scripts), encoding="utf-8")
    for player in scenario.player_manager.players:
        if player.ai_script:
            (folder / f"player {int(player.player_id)}.per").write_text(player.ai_script, encoding="utf-8")
    return folder


if __name__ == "__main__":
    print("Wrote", convert(sys.argv[1], sys.argv[2]))
```

The result is for reading and comparing. It cannot be turned back into a scenario, for it leaves out the map and the units. To change the scenario, edit it in the editor or with a build script.

---

### 11

> **They ask:** How do I turn a recorded game into a spreadsheet?

**Vitruvius:** A recording keeps the players' orders, so we can copy them out like a clerk at the census:

```python
"""List every building, technology and unit order in a recorded game, as a spreadsheet.
Usage: python replay_to_csv.py game.aoe2record orders.csv
Needs: pip install mgz
"""
import csv, sys
from mgz.model import parse_match


def convert(source, target):
    with open(source, "rb") as f:
        match = parse_match(f)
    wanted = {"BUILD": "building", "RESEARCH": "technology", "DE_QUEUE": "unit"}
    count = 0
    with open(target, "w", newline="", encoding="utf-8") as f:
        sheet = csv.writer(f)
        sheet.writerow(["seconds", "player", "order", "thing", "x", "y"])
        for a in match.actions:
            if a.type.name not in wanted: continue
            place = a.position
            sheet.writerow([round(a.timestamp.total_seconds()), a.player.number if a.player else "", a.type.name,
                            a.payload.get(wanted[a.type.name], ""),
                            round(place.x) if place else "", round(place.y) if place else ""])
            count += 1
    return count


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]), "orders written")
```

Open `orders.csv` in any spreadsheet and sort it by player.

**Mind this:** an order is not a result. A queued villager may have been cancelled, and a house may never have been finished. The parser also needs updating when the game changes its recording format.

---

### 12

> **They ask:** Convert a replay into a scenario I can edit.

**Vitruvius:** A pretty piece of alchemy: the battlefield of an old game, rebuilt so that you may alter it.

**The road it travels**
1. `mgz` reads the recording.
2. We take the ground, the heights and the objects present at the start.
3. `AoE2ScenarioParser` lays them out again in a new scenario.

```python
"""Rebuild the opening map of a recorded game as a scenario you can edit.
Usage: python replay_to_scenario.py game.aoe2record "My Map.aoe2scenario"
Needs: pip install mgz AoE2ScenarioParser==0.9.9
Copies the ground, the heights and the starting objects. It does not copy the play.
"""
import sys
from mgz.model import parse_match
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario


def convert(source, target):
    with open(source, "rb") as f:
        match = parse_match(f)
    scenario = AoE2DEScenario.from_default()
    ground = scenario.map_manager
    ground.map_size = match.map.dimension
    for tile in match.map.tiles:
        here = ground.get_tile(tile.position.x, tile.position.y)
        here.terrain_id, here.elevation = tile.terrain, tile.elevation
    scenario.player_manager.active_players = len(match.players)
    groups = [(0, match.gaia)] + [(p.number, p.objects) for p in match.players]
    placed = 0
    for player, things in groups:
        for thing in things:
            place = thing.position
            if place and 0 <= place.x < match.map.dimension and 0 <= place.y < match.map.dimension:
                scenario.unit_manager.add_unit(player, thing.object_id, place.x, place.y)
                placed += 1
    scenario.write_to_file(str(target))
    return placed


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]), "objects placed")
```

**What does not come across:** the play itself, the civilizations and the players' names. Set those in the editor afterwards.

Both libraries must understand your game version. Open the result in the editor and look over the edges before building upon it.

---

### 13

> **They ask:** Can I turn a picture into a map?

**Vitruvius:** You can, and it is a pleasant way to work: you paint, and the ground obeys.

```python
"""Turn a small painting into the ground of a scenario. One pixel becomes one tile.
Usage: python picture_to_scenario.py painting.png "My Map.aoe2scenario"
Needs: pip install pillow AoE2ScenarioParser==0.9.9
Paint a square picture, up to 240 pixels wide. Each pixel takes the nearest colour below.
"""
import sys
from PIL import Image
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

COLOURS = {(0, 160, 0): TerrainId.GRASS_1, (0, 0, 255): TerrainId.WATER_SHALLOW, (255, 220, 120): TerrainId.BEACH,
           (140, 90, 40): TerrainId.DIRT_1, (255, 255, 255): TerrainId.SNOW}


def nearest(pixel):
    return COLOURS[min(COLOURS, key=lambda c: sum((a - b) ** 2 for a, b in zip(c, pixel)))]


def convert(source, target):
    picture = Image.open(source).convert("RGB")
    if picture.width != picture.height or picture.width > 240:
        raise SystemExit("The picture must be square and at most 240 pixels wide.")
    scenario = AoE2DEScenario.from_default()
    ground = scenario.map_manager
    ground.map_size = size = picture.width
    # The picture's top left corner becomes tile 0, 0: the left corner of the diamond in the game.
    for x in range(size):
        for y in range(size):
            ground.get_tile(x, y).terrain_id = nearest(picture.getpixel((x, y)))
    scenario.write_to_file(str(target))
    return size


if __name__ == "__main__":
    print("Map size:", convert(sys.argv[1], sys.argv[2]))
```

**Three hints**
- Paint with solid colours. Soft edges give stray tiles of the wrong terrain.
- The game turns the map like a diamond. The top left corner of your picture becomes the left corner on screen.
- This sets terrain only. Forest ground needs trees placed on it as objects.

It makes a fixed scenario, not a random map. For land that changes every game, write an `.rms`.

---

### 14

> **They ask:** I keep my balance changes in a spreadsheet. Can that become XS?

**Vitruvius:** By all means. Let the ledger rule, and the script follow. Give the sheet these columns:

```csv
player, unit_id, attribute, value
1, 74, cHitpoints, 60
2, 93, cHitpoints, 55
```

Then run:

```python
"""Turn a spreadsheet of unit changes into an XS script.
Usage: python table_to_xs.py changes.csv changes.xs
The sheet needs the columns: player, unit_id, attribute, value     e.g.  1, 74, cHitpoints, 60
"""
import csv, sys


def convert(source, target):
    lines = ["// Made by table_to_xs.py. Change the spreadsheet, not this file.", "void applyTable() {"]
    with open(source, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f, skipinitialspace=True):
            lines.append(f"    xsEffectAmount(cSetAttribute, {int(row['unit_id'])}, {row['attribute'].strip()}, "
                         f"{float(row['value'])}, {int(row['player'])});")
    lines += ["}", ""]
    with open(target, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines) - 4


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]), "changes written")
```

The first row above becomes `xsEffectAmount(cSetAttribute, 74, cHitpoints, 60.0, 1);`, which sets player 1's Militia to 60 hit points. Call `applyTable()` once at the start of the scenario.

Begin with simple values such as hit points. Attack and armour also depend on a damage class, so they need more care.

---

### 15

> **They ask:** How do I convert an RMS file into a scenario?

**Vitruvius:** Let the game do it. In the scenario editor, choose a random map, select your script and generate it. Then save the result as a scenario.

You keep one version of the map, frozen as it fell. The script's chance is lost. There is no tool I know that turns the finished scenario back into the original script.

---

### 16

> **They ask:** Can I convert a scenario back into a random map script?

**Vitruvius:** Not faithfully. A scenario is a finished statue; a random map script is the instruction to the sculptor. The scenario says that a tree stands at 14, 60. It does not say why, or what might have stood there instead.

What can be done is to measure it and write a new script in its spirit: how much water, how many forests, how far each player's gold lies from the town. Show me the scenario, and we can begin with those measurements.

---

### 17

> **They ask:** Can I turn JSON back into a replay?

**Vitruvius:** No tool I know of does it. Exporting to JSON reads the recording into a convenient summary, and some of the original is left behind. If you want to preserve a game, keep the `.aoe2record` file itself.

---

### 18

> **They ask:** How do I update an old scenario to the newest version?

**Vitruvius:** Open it in the scenario editor and save it. That brings it to the current version.

Loading and saving it with AoE2ScenarioParser does not. An old scenario of version 1.41 is still 1.41 afterwards.

---

### 19

> **They ask:** How do I convert a WAV file to 48 kHz stereo?

**Vitruvius:** With FFmpeg:
```bash
ffmpeg -i input.wav -ar 48000 -sample_fmt s16 -ac 2 output.wav
```
`-ar` sets the sample rate, `-sample_fmt s16` gives 16-bit sound, and `-ac 2` makes it stereo. The original file is untouched.

---

### 20

> **They ask:** Plan a pipeline from a replay to a playable scenario with new rules.

**Vitruvius:** Salve! A long road, but every milestone stands. *Per partes*, piece by piece.

1. **Replay to scenario.** Copy the ground, heights and starting objects from the `.aoe2record`. Now you have a map you can edit.
2. **Replay to spreadsheet.** Export the orders to `.csv`. See when each player reached for soldiers, and choose your timings from that.
3. **Spreadsheet to XS.** Keep unit changes in a second `.csv`, and generate the script from it.
4. **Build.** A Python program opens the scenario from step 1, adds the triggers and puts the XS and the `.per` inside.
5. **Scenario to text.** Take the finished work apart again, and compare the script and the AI with your originals.

**Where things go wrong**
- Never edit a generated file. Change its source and run the step again.
- Keep the map from step 1 separate from the finished scenario, or each build will add everything twice.
- Step 5 proves the parts arrived. Only playing proves that they work.

Shall I write the build program first, or start with your replay?

---

[Back to the list](README.md)
