"""Build next_class/hooks_v1.jsonl: how the files of a mod take hold of each other.   python3 scripts/hook_lessons.py
The Rubicon whole, and short lessons on each hook. The project's files are read from where they are built and tested, so a lesson cannot show an old copy.
Facts: UGC guide on XS (1.2, 1.3, 'Each AI runs its XS code separately'), Zetnus's guide (#includeXS, connections), the AI scripters' reference (include after load)."""
import csv, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; HOME = ROOT / 'next_class/projects/rubicon'
KINDS = {'.xs': 'xs', '.per': 'per', '.py': 'python', '.md': 'markdown', '.rms': 'rms'}
SOURCES = ['source/Rubicon.rms', 'source/river.xs', 'source/rubicon.xs', 'source/senate.xs', 'source/Senatus.per', 'source/Senatus/town.per', 'build.py']


def whole(names):
    out = ''
    for n in names:
        body = re.sub(r'!\[[^\]]*\]\([^)]*\)\n\n', '', (HOME / n).read_text(encoding='utf-8')); out += f'\n## `{n}`\n````{KINDS[Path(n).suffix]}\n{body.rstrip()}\n````\n'
    return out


PROJECT = ("Vitruvius, build me the Rubicon! A random map with the river in the middle, something that notices when a player marches an army over it, and a computer opponent who leaves everyone in peace until that happens and then goes to war. All the files please. Definitive Edition.",
"""Salve, Imperator! One small river, and the whole Republic hangs upon it. Caesar brought a single legion to its bank; five soldiers shall suffice for you.

## The plan
One mod with three parts that must take hold of each other:

1. **The map** paints the river and its three fords, and loads `rubicon.xs`.
2. **The script** looks at one player each second. Whoever has five soldiers on the far bank is named before all, and paid 300 gold once.
3. **The opponent, Senatus,** builds his town in peace. When an enemy crosses, he makes war on that player and no other.

**The one trap.** It would be natural to let the map's script tell Senatus that someone has crossed. It cannot: every computer opponent runs its XS apart from the map, with variables of its own, and the message would vanish without an error. So Senatus gets a small script, `senate.xs`, and looks at the river himself. What both must know, namely where the river lies and who counts as across, stands once in `river.xs`, and both include it.

**How the files connect**

| From | To | By |
|---|---|---|
| `Rubicon.rms` | `rubicon.xs` | `#includeXS rubicon.xs`, without quotation marks |
| `rubicon.xs`, `senate.xs` | `river.xs` | `include "river.xs";` |
| `Senatus.per` | `Senatus/town.per` | `(load "Senatus/town")` |
| `Senatus.per` | `senate.xs` | `(include "senate.xs")`, after every `load` |
| `Senatus.per` | the function | `(xs-script-call "askTheRiver")` |
| `senate.xs` | the rules | `xsSetGoal`, into goal 101 |

Numbers that two files share, such as the goal and the width of the bank, are written once in `build.py`, which puts them where a mark like `@BANK@` stands.
{files}
## Before you cross
Put the files into a folder as they are named here, run `python build.py`, and copy `out/Rubicon` into your local mods folder. Choose the map Rubicon and the computer player Senatus. Odd seats have the north bank, even seats the south.

I have tried the crossing and the decisions of Senatus outside the game, but I have not seen them played. Look first for the message about the Rubicon: if it is missing, the map did not load its script. Then cross with five soldiers and wait ten seconds. If Senatus stays silent, look at his `include`.

*Iacta alea est*, as Suetonius has Caesar say. Or do you still hesitate?""")

MAP_HOOK = '''```rms
<PLAYER_SETUP>
random_placement
#includeXS greeting.xs
```

And `greeting.xs`:

```xs
void main() {
    xsChatData("The map has found its script.");
}
```'''
SHORT = [
 ("How do I hook an XS script to my random map?", "With one line in the map, `#includeXS` and the name of the file:\n\n" + MAP_HOOK + "\n\n`main()` runs by itself when the map is made. In a mod the map lies in `resources/_common/random-map-scripts` and the script in `resources/_common/xs`. Write no quotation marks around the name, and give the file a name without spaces."),
 ("whats the smallest test to see if my rms really loads the xs file", "Let the script say one sentence:\n\n" + MAP_HOOK + "\n\nIf the sentence appears in the chat when the game begins, the hook holds. If not, look at the name, at the ending `.xs`, and whether the file lies in the `xs` folder."),
 ('`#includeXS "my script.xs"` does nothing in my map. Why?', "The quotation marks are at fault: `#includeXS` does not accept them around the name. Without them a name with a space cannot be written, so rename the file as well:\n\n```rms\n#includeXS my_script.xs\n```"),
 ("How can my XS do something again and again on a random map, not only at the start?", "With a rule. `main()` runs once; an active rule runs again and again:\n\n```xs\nrule everyMinute\n    active\n    minInterval 60\n    maxInterval 60\n{\n    xsChatData(\"%d seconds have passed.\", xsGetGameTime());\n}\n```\n\nThe map needs nothing more than its `#includeXS` line."),
 ("Can the XS of my random map set a goal for the computer player?", "No, not by `xsSetGoal` from the map's script. That function writes into the goals of the AI that runs the script, and every AI runs its XS apart from the map.\n\nLet the AI load a script of its own and look for itself:\n\n```per\n(include \"watch.xs\")\n\n(defrule\n\t(true)\n=>\n\t(xs-script-call \"lookAround\")\n)\n```\n\nIn `watch.xs` the function `lookAround` may then call `xsSetGoal(101, 1);`, and the rules ask `(goal 101 1)`."),
 ("My map's xs and my AI's xs both include the same file, but a variable changed in one is not changed in the other. Is that a bug?", "No, that is how it works. Each of them runs its own copy, with its own variables. What they share is the text of the file: the sums and the constants, not the memory.\n\nSo let both work out the same thing from what they see in the game, such as where the soldiers stand. Then they agree without speaking to each other."),
 ("In which order do load and include go in a .per file?", "Every `load` first, then the `include`:\n\n```per\n(load \"Senatus/town\")\n(include \"senate.xs\")\n```\n\n`load` brings in another `.per` file, `include` an `.xs` file. If a `load` comes after the `include`, the script may not be loaded, and no error tells you."),
 ("where do i put the xs file for my AI mod, next to the .per?", "No. In a mod it belongs in `resources/_common/xs`, while the `.per` and the `.ai` lie in `resources/_common/ai`. A path from the one folder to the other, such as `..\\ai\\watch.xs`, does not work in a mod. In the `.per` write only the name: `(include \"watch.xs\")`."),
 ("How does one XS file use the functions of another?", "With `include`, quotation marks and a semicolon:\n\n```xs\ninclude \"river.xs\";\n```\n\nThere is no `#` before it. `#includeXS` belongs to the map, `(include \"river.xs\")` to an AI, and this form to XS itself."),
 ("May the XS script of my AI give the AI extra gold?", "I advise against it. An AI's script runs only on the computer of the host. If it changes the game there, the games of the others could differ from his; I know of no source that calls it safe.\n\nLet an AI's script only look and set goals. What changes the game belongs in the script of the map or the scenario, which runs for everyone."),
 ("I painted a beach with one connection and then replaced the beach with water in a second one, but in DE there is no water.", "In DE a connection sees the ground as it was before all connections, so the second finds no beach. One line before the first connection brings back the old way:\n\n```rms\n<CONNECTION_GENERATION>\naccumulate_connections\ncreate_connect_land_zones 101 102 {\n  default_terrain_replacement BEACH\n  terrain_size GRASS 4 0\n}\ncreate_connect_land_zones 101 102 {\n  replace_terrain BEACH WATER\n  terrain_size BEACH 2 0\n}\n```\n\nThe lands with zone 101 and 102 stand at the two ends of the river."),
 ("What files does a mod need if it has a map, a script and its own AI?", "These seven:\n\n```\nMy Mod/\n  info.json\n  resources/_common/\n    random-map-scripts/My Map.rms\n    random-map-scripts/My Map.png     the icon\n    xs/my_map.xs                      loaded by the map\n    xs/my_ai.xs                       loaded by the AI\n    ai/My AI.ai                       empty: it puts the name in the list\n    ai/My AI.per                      the rules\n```\n\nThe map names its script with `#includeXS my_map.xs`, the AI with `(include \"my_ai.xs\")`. If the AI needs no script, leave out `my_ai.xs`."),
]


def rows(): return [(PROJECT[0], PROJECT[1].replace('{files}', whole(SOURCES)), 'Rubicon, whole')] + [(q, a, 'a hook') for q, a in SHORT]


if __name__ == '__main__':
    R = rows(); turn = lambda role, t: {'role': role, 'parts': [{'text': t}]}
    (ROOT / 'next_class/hooks_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn('user', q), turn('model', a)]}, ensure_ascii=False) + '\n' for q, a, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/hooks_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; next_class/projects/rubicon' if 'whole' in k else 'our own words; facts from ugc.aoe2.rocks, Zetnus and the AI scripters'] for i, (_, _, k) in enumerate(R, 1))
    print(len(R), 'lessons; the longest', max(len(a) for _, a, _ in R), 'characters')
