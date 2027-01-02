# New technologies: data mods, page 1 of 6

### 1

> **They ask:** Can you design a new technology for the Ethiopians? I have no idea yet what it should do.

**Vitruvius:** Here is a proposal: **Lion of Judah**, the banner goes before them. Name, price and effect are easy to change afterwards.

- Shotel Warrior, Elite Shotel Warrior: +10 hit points
- Castle, Imperial Age, 450 food and 450 gold, 45 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 574                 # Royal Heirs, which only the Ethiopians have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Lion of Judah', [
    EffectCommand(4, 1016, -1, 0, 10.0),            # Shotel Warrior: +10 hit points
    EffectCommand(4, 1018, -1, 0, 10.0),            # Elite Shotel Warrior: +10 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Lion of Judah'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 450, 1),
    ResearchResourceCost(GOLD, 450, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=45, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Lion of Judah is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Lion of Judah"
8900 "Research Lion of Judah"
28900 "Research <b>Lion of Judah</b> (‹cost›)<br>\nShotel Warrior, Elite Shotel Warrior: +10 hit points"
17900 "Lion of Judah: Shotel Warrior, Elite Shotel Warrior: +10 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Ethiopians.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 2

> **They ask:** What is the packed value for +1 attack of class 3 (pierce)?

**Vitruvius:** 769.

The class times 256, plus the amount: 3 x 256 + 1 = 769. In Python I would write it so that one can read it later: `(3 * 256 + 1)`.

---

### 3

> **They ask:** make me a new unique tech for Romans

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Marius' Mules**, every man carries his own baggage.

- Centurion, Elite Centurion: +15 hit points
- Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: speed +5 percent
- Barracks, Castle Age, 400 food and 200 gold, 45 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 883                 # Ballistas, which only the Romans have
CASTLE_AGE, BARRACKS = 102, 12
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect("Marius' Mules", [
    EffectCommand(4, 1790, -1, 0, 15.0),            # Centurion: +15 hit points
    EffectCommand(4, 1792, -1, 0, 15.0),            # Elite Centurion: +15 hit points
    EffectCommand(5, 74, -1, 5, 1.05),              # Militia: speed +5 percent
    EffectCommand(5, 75, -1, 5, 1.05),              # Man-at-Arms: speed +5 percent
    EffectCommand(5, 77, -1, 5, 1.05),              # Long Swordsman: speed +5 percent
    EffectCommand(5, 473, -1, 5, 1.05),             # Two-Handed Swordsman: speed +5 percent
    EffectCommand(5, 567, -1, 5, 1.05),             # Champion: speed +5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = "Marius' Mules"
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 400, 1),
    ResearchResourceCost(GOLD, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == BARRACKS}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == BARRACKS}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=BARRACKS, research_time=45, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print("Marius' Mules is technology", len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Marius' Mules"
8900 "Research Marius' Mules"
28900 "Research <b>Marius' Mules</b> (‹cost›)<br>\nCenturion, Elite Centurion: +15 hit points; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: speed +5 percent"
17900 "Marius' Mules: Centurion, Elite Centurion: +15 hit points; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Romans.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 4

> **They ask:** Bimaristan is gone! In its place stands my new technology.
>
> ```python
> tech = dat.techs[28]
> tech.name = 'Furusiyya'
> dat.techs.append(tech)
> ```

**Vitruvius:** You have not made a copy. `tech` **is** Bimaristan, under a second name, so every change strikes the original. Copy it:

```python
import copy

tech = copy.deepcopy(dat.techs[28])
tech.name = 'Furusiyya'
dat.techs.append(tech)
```

---

### 5

> **They ask:** Nobody should be able to research Ballistics in my mod.

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

dat.techs[93].research_locations = []        # Ballistics: no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 6

> **They ask:** I want a new technology for the Goths, "Spoils of Rome": infantry that tears down buildings.

**Vitruvius:** **Spoils of Rome**, they know where the gold lies. First the effect, then the technology.

- Huskarl, Elite Huskarl: +4 attack against buildings
- Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 attack against buildings
- Barracks, Imperial Age, 500 food and 300 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 16                 # Anarchy, which only the Goths have
IMPERIAL_AGE, BARRACKS = 103, 12
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Spoils of Rome', [
    EffectCommand(4, 41, -1, 9, (11 * 256 + 4)),    # Huskarl: +4 attack against buildings
    EffectCommand(4, 555, -1, 9, (11 * 256 + 4)),   # Elite Huskarl: +4 attack against buildings
    EffectCommand(4, 74, -1, 9, (11 * 256 + 2)),    # Militia: +2 attack against buildings
    EffectCommand(4, 75, -1, 9, (11 * 256 + 2)),    # Man-at-Arms: +2 attack against buildings
    EffectCommand(4, 77, -1, 9, (11 * 256 + 2)),    # Long Swordsman: +2 attack against buildings
    EffectCommand(4, 473, -1, 9, (11 * 256 + 2)),   # Two-Handed Swordsman: +2 attack against buildings
    EffectCommand(4, 567, -1, 9, (11 * 256 + 2)),   # Champion: +2 attack against buildings
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Spoils of Rome'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 500, 1),
    ResearchResourceCost(GOLD, 300, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == BARRACKS}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == BARRACKS}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=BARRACKS, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Spoils of Rome is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Spoils of Rome"
8900 "Research Spoils of Rome"
28900 "Research <b>Spoils of Rome</b> (‹cost›)<br>\nHuskarl, Elite Huskarl: +4 attack against buildings; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 attack against buildings"
17900 "Spoils of Rome: Huskarl, Elite Huskarl: +4 attack against buildings; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 attack against buildings"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Goths.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I have it in the Castle Age already?

**Vitruvius:** Yes. The ages are technologies too, and this is the one it waits for:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)     # Castle Age
```

Mind the balance: what is fair in the Imperial Age may decide the game one age earlier. I would make it a little weaker or dearer.

---

### 7

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(2, 1155, 1, -1, 0.0)`

**Vitruvius:** It makes the Imperial Skirmisher available. Type 2 switches a unit on (1) or off (0).

---

### 8

> **They ask:** I want Huns to have a third unique technology.

**Vitruvius:** Gladly. Since the choice is mine, I give them **Scourge**: where they ride, no house stands. If you had something else in mind, say so, and I change it.

- Tarkan, Elite Tarkan: +5 attack against buildings, speed +5 percent
- Castle, Imperial Age, 500 food and 400 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 483                 # Marauders, which only the Huns have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Scourge', [
    EffectCommand(4, 755, -1, 9, (11 * 256 + 5)),   # Tarkan: +5 attack against buildings
    EffectCommand(4, 757, -1, 9, (11 * 256 + 5)),   # Elite Tarkan: +5 attack against buildings
    EffectCommand(5, 755, -1, 5, 1.05),             # Tarkan: speed +5 percent
    EffectCommand(5, 757, -1, 5, 1.05),             # Elite Tarkan: speed +5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Scourge'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 500, 1),
    ResearchResourceCost(GOLD, 400, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Scourge is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Scourge"
8900 "Research Scourge"
28900 "Research <b>Scourge</b> (‹cost›)<br>\nTarkan, Elite Tarkan: +5 attack against buildings, speed +5 percent"
17900 "Scourge: Tarkan, Elite Tarkan: +5 attack against buildings, speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Huns.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 9

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(5, 93, -1, 0, 0.8)`

**Vitruvius:** It multiplies the number of hit points of the Spearman by 0.8, so it falls by 20 percent.

---

### 10

> **They ask:** In my data mod Bloodlines should cost 150 food and 25 gold and take 15 seconds.

**Vitruvius:** Bloodlines is technology 435, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[435]          # Bloodlines
tech.resource_costs = (
    ResearchResourceCost(FOOD, 150, 1),
    ResearchResourceCost(GOLD, 25, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 15

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 11

> **They ask:** New tech for the Slavs please, called "Druzhina Oath": Boyars with 20 more HP.

**Vitruvius:** **Druzhina Oath**, the prince's own company. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

- Boyar, Elite Boyar: +20 hit points
- Castle, Imperial Age, 600 food and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 455                 # Detinets, which only the Slavs have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Druzhina Oath', [
    EffectCommand(4, 876, -1, 0, 20.0),             # Boyar: +20 hit points
    EffectCommand(4, 878, -1, 0, 20.0),             # Elite Boyar: +20 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Druzhina Oath'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 600, 1),
    ResearchResourceCost(GOLD, 500, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Druzhina Oath is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Druzhina Oath"
8900 "Research Druzhina Oath"
28900 "Research <b>Druzhina Oath</b> (‹cost›)<br>\nBoyar, Elite Boyar: +20 hit points"
17900 "Druzhina Oath: Boyar, Elite Boyar: +20 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Slavs.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 12

> **They ask:** My technology is available from the first second of the game.
>
> ```python
> tech.required_techs = (103, -1, -1, -1, -1, -1)
> tech.required_tech_count = 0
> ```

**Vitruvius:** The list says what is needed, but the count says **how many** of them must be done, and yours says none:

```python
tech.required_techs = (103, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
```

---

### 13

> **They ask:** Change the price of Chemistry to 250 food, 100 gold, research time 30 s. Python.

**Vitruvius:** Chemistry is technology 47, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[47]          # Chemistry
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 100, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 30

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 14

> **They ask:** I want to make a new technology for the Turks civ

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Corps of the Hearth**, steady hands.

- Janissary, Elite Janissary: +1 range
- Castle, Imperial Age, 500 food and 700 gold, 60 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 491                 # Sipahi, which only the Turks have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Corps of the Hearth', [
    EffectCommand(4, 46, -1, 12, 1.0),              # Janissary: +1 range
    EffectCommand(4, 557, -1, 12, 1.0),             # Elite Janissary: +1 range
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Corps of the Hearth'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 500, 1),
    ResearchResourceCost(GOLD, 700, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=60, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Corps of the Hearth is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Corps of the Hearth"
8900 "Research Corps of the Hearth"
28900 "Research <b>Corps of the Hearth</b> (‹cost›)<br>\nJanissary, Elite Janissary: +1 range"
17900 "Corps of the Hearth: Janissary, Elite Janissary: +1 range"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Turks.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 15

> **They ask:** I want a new technology for the Franks, "Oath of the Peers": 10 more HP for the knight line.

**Vitruvius:** **Oath of the Peers**, knights who swore not to fall first. First the effect, then the technology.

- Knight, Cavalier, Paladin: +10 hit points
- Stable, Imperial Age, 700 food and 500 gold, 60 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 83                 # Bearded Axe, which only the Franks have
IMPERIAL_AGE, STABLE = 103, 101
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Oath of the Peers', [
    EffectCommand(4, 38, -1, 0, 10.0),              # Knight: +10 hit points
    EffectCommand(4, 283, -1, 0, 10.0),             # Cavalier: +10 hit points
    EffectCommand(4, 569, -1, 0, 10.0),             # Paladin: +10 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Oath of the Peers'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 700, 1),
    ResearchResourceCost(GOLD, 500, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == STABLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == STABLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=STABLE, research_time=60, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Oath of the Peers is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Oath of the Peers"
8900 "Research Oath of the Peers"
28900 "Research <b>Oath of the Peers</b> (‹cost›)<br>\nKnight, Cavalier, Paladin: +10 hit points"
17900 "Oath of the Peers: Knight, Cavalier, Paladin: +10 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Franks.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Let it also give Monks 10 more hit points.

**Vitruvius:** One more line in the list of effects:

```python
    EffectCommand(4, 125, -1, 0, 10.0),             # Monk: +10 hit points
```

An effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.

---

### 16

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 692, -1, 0, 20.0)`

**Vitruvius:** It gives the Berserk 20 more hit points. 4 means "add", 692 is the unit, 0 the hit points.

---

### 17

> **They ask:** I want a new technology for the Malians, "Gold of Bambuk": Gbetos that cost 10 gold less.

**Vitruvius:** **Gold of Bambuk**, there is enough of it. First the effect, then the technology.

- Gbeto, Elite Gbeto: -10 gold cost
- Castle, Castle Age, 300 food and 300 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 576                 # Tigui, which only the Malians have
CASTLE_AGE, CASTLE = 102, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Gold of Bambuk', [
    EffectCommand(4, 1013, -1, 105, -10.0),         # Gbeto: -10 gold cost
    EffectCommand(4, 1015, -1, 105, -10.0),         # Elite Gbeto: -10 gold cost
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Gold of Bambuk'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 300, 1),
    ResearchResourceCost(GOLD, 300, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Gold of Bambuk is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Gold of Bambuk"
8900 "Research Gold of Bambuk"
28900 "Research <b>Gold of Bambuk</b> (‹cost›)<br>\nGbeto, Elite Gbeto: -10 gold cost"
17900 "Gold of Bambuk: Gbeto, Elite Gbeto: -10 gold cost"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Malians.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Let it also give Monks 10 more hit points.

**Vitruvius:** One more line in the list of effects:

```python
    EffectCommand(4, 125, -1, 0, 10.0),             # Monk: +10 hit points
```

An effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.

---

### 18

> **They ask:** I want a new technology for the Ethiopians, "Lion of Judah": Shotel Warriors with 10 more HP.

**Vitruvius:** **Lion of Judah**, the banner goes before them. First the effect, then the technology.

- Shotel Warrior, Elite Shotel Warrior: +10 hit points
- Castle, Imperial Age, 450 food and 450 gold, 45 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 574                 # Royal Heirs, which only the Ethiopians have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Lion of Judah', [
    EffectCommand(4, 1016, -1, 0, 10.0),            # Shotel Warrior: +10 hit points
    EffectCommand(4, 1018, -1, 0, 10.0),            # Elite Shotel Warrior: +10 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Lion of Judah'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 450, 1),
    ResearchResourceCost(GOLD, 450, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=45, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Lion of Judah is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Lion of Judah"
8900 "Research Lion of Judah"
28900 "Research <b>Lion of Judah</b> (‹cost›)<br>\nShotel Warrior, Elite Shotel Warrior: +10 hit points"
17900 "Lion of Judah: Shotel Warrior, Elite Shotel Warrior: +10 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Ethiopians.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Could my allies get the bonus too?

**Vitruvius:** Yes. Add 10 to the first number of each `EffectCommand`: 4 becomes 14. These are the same commands "for the team". You research it, and the allies have it as well.

```python
    EffectCommand(14, 1016, -1, 0, 10.0),            # Shotel Warrior: +10 hit points
    EffectCommand(14, 1018, -1, 0, 10.0),            # Elite Shotel Warrior: +10 hit points
```

An ally gains only if he has such units: these are Shotel Warrior, Elite Shotel Warrior.

---

### 19

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(5, 125, -1, 0, 1.2)`

**Vitruvius:** It multiplies the number of hit points of the Monk by 1.2, so it grows by 20 percent.

---

### 20

> **They ask:** I want a new technology for the Koreans, "Iron Wagons": War Wagons with 2 more pierce armour.

**Vitruvius:** **Iron Wagons**, plates on the wood. First the effect, then the technology.

- War Wagon, Elite War Wagon: +2 pierce armour
- Castle, Imperial Age, 500 wood and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 486                 # Eupseong, which only the Koreans have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Iron Wagons', [
    EffectCommand(4, 827, -1, 8, (3 * 256 + 2)),    # War Wagon: +2 pierce armour
    EffectCommand(4, 829, -1, 8, (3 * 256 + 2)),    # Elite War Wagon: +2 pierce armour
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Iron Wagons'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 500, 1),
    ResearchResourceCost(GOLD, 500, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Iron Wagons is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Iron Wagons"
8900 "Research Iron Wagons"
28900 "Research <b>Iron Wagons</b> (‹cost›)<br>\nWar Wagon, Elite War Wagon: +2 pierce armour"
17900 "Iron Wagons: War Wagon, Elite War Wagon: +2 pierce armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Koreans.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I have it in the Castle Age already?

**Vitruvius:** Yes. The ages are technologies too, and this is the one it waits for:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)     # Castle Age
```

Mind the balance: what is fair in the Imperial Age may decide the game one age earlier. I would make it a little weaker or dearer.

---

### 21

> **They ask:** I want a new technology for the Romans: infantry with +2 pierce armour but 5 percent slower.

**Vitruvius:** **Testudo**, a roof of shields, and slower feet under it. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

- Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 pierce armour, speed -5 percent
- Barracks, Imperial Age, 500 food and 350 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 883                 # Ballistas, which only the Romans have
IMPERIAL_AGE, BARRACKS = 103, 12
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Testudo', [
    EffectCommand(4, 74, -1, 8, (3 * 256 + 2)),     # Militia: +2 pierce armour
    EffectCommand(4, 75, -1, 8, (3 * 256 + 2)),     # Man-at-Arms: +2 pierce armour
    EffectCommand(4, 77, -1, 8, (3 * 256 + 2)),     # Long Swordsman: +2 pierce armour
    EffectCommand(4, 473, -1, 8, (3 * 256 + 2)),    # Two-Handed Swordsman: +2 pierce armour
    EffectCommand(4, 567, -1, 8, (3 * 256 + 2)),    # Champion: +2 pierce armour
    EffectCommand(5, 74, -1, 5, 0.95),              # Militia: speed -5 percent
    EffectCommand(5, 75, -1, 5, 0.95),              # Man-at-Arms: speed -5 percent
    EffectCommand(5, 77, -1, 5, 0.95),              # Long Swordsman: speed -5 percent
    EffectCommand(5, 473, -1, 5, 0.95),             # Two-Handed Swordsman: speed -5 percent
    EffectCommand(5, 567, -1, 5, 0.95),             # Champion: speed -5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Testudo'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 500, 1),
    ResearchResourceCost(GOLD, 350, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == BARRACKS}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == BARRACKS}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=BARRACKS, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Testudo is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Testudo"
8900 "Research Testudo"
28900 "Research <b>Testudo</b> (‹cost›)<br>\nMilitia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 pierce armour, speed -5 percent"
17900 "Testudo: Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 pierce armour, speed -5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Romans.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 22

> **They ask:** I want +9 camels attack in an effect command. What number goes into d?

**Vitruvius:** 7689.

The class times 256, plus the amount: 30 x 256 + 9 = 7689. In Python I would write it so that one can read it later: `(30 * 256 + 9)`.

---

### 23

> **They ask:** I want a new technology for the Italians, "Banco di San Giorgio": faster Trade Carts that survive longer.

**Vitruvius:** **Banco di San Giorgio**, merchants who can pay for guards. First the effect, then the technology.

- Trade Cart (Empty), Trade Cart (Full): speed +10 percent, +50 hit points
- Market, Castle Age, 200 food and 200 wood, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 499                 # Silk Road, which only the Italians have
CASTLE_AGE, MARKET = 102, 84
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Banco di San Giorgio', [
    EffectCommand(5, 128, -1, 5, 1.1),              # Trade Cart (Empty): speed +10 percent
    EffectCommand(5, 204, -1, 5, 1.1),              # Trade Cart (Full): speed +10 percent
    EffectCommand(4, 128, -1, 0, 50.0),             # Trade Cart (Empty): +50 hit points
    EffectCommand(4, 204, -1, 0, 50.0),             # Trade Cart (Full): +50 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Banco di San Giorgio'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 200, 1),
    ResearchResourceCost(WOOD, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == MARKET}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == MARKET}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=MARKET, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Banco di San Giorgio is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Banco di San Giorgio"
8900 "Research Banco di San Giorgio"
28900 "Research <b>Banco di San Giorgio</b> (‹cost›)<br>\nTrade Cart (Empty), Trade Cart (Full): speed +10 percent, +50 hit points"
17900 "Banco di San Giorgio: Trade Cart (Empty), Trade Cart (Full): speed +10 percent, +50 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Italians.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Let it also give Monks 10 more hit points.

**Vitruvius:** One more line in the list of effects:

```python
    EffectCommand(4, 125, -1, 0, 10.0),             # Monk: +10 hit points
```

An effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.

---

### 24

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(14, 557, -1, 9, 5121.0)`

**Vitruvius:** It gives the Elite Janissary of the whole team 1 more attack of class 20 (siege units).

In the attributes 8 and 9 the last number holds two things at once: 5121 = 20 x 256 + 1.

---

### 25

> **They ask:** Persians data mod: cheaper and faster War Elephants, as something you research in the Castle.

**Vitruvius:** **Royal Stables**, the king feeds them himself. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

- War Elephant, Elite War Elephant: speed +15 percent, -30 food cost
- Castle, Imperial Age, 800 food and 500 gold, 60 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 488                 # Kamandaran, which only the Persians have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Royal Stables', [
    EffectCommand(5, 239, -1, 5, 1.15),             # War Elephant: speed +15 percent
    EffectCommand(5, 558, -1, 5, 1.15),             # Elite War Elephant: speed +15 percent
    EffectCommand(4, 239, -1, 103, -30.0),          # War Elephant: -30 food cost
    EffectCommand(4, 558, -1, 103, -30.0),          # Elite War Elephant: -30 food cost
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Royal Stables'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 800, 1),
    ResearchResourceCost(GOLD, 500, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=60, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Royal Stables is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Royal Stables"
8900 "Research Royal Stables"
28900 "Research <b>Royal Stables</b> (‹cost›)<br>\nWar Elephant, Elite War Elephant: speed +15 percent, -30 food cost"
17900 "Royal Stables: War Elephant, Elite War Elephant: speed +15 percent, -30 food cost"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Persians.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 26

> **They ask:** How do I add a new technology for the Japanese?

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Folded Steel**, a blade beaten and folded many times.

- Samurai, Elite Samurai: +2 melee attack, +1 melee armour
- Castle, Imperial Age, 500 food and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 484                 # Yasama, which only the Japanese have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Folded Steel', [
    EffectCommand(4, 291, -1, 9, (4 * 256 + 2)),    # Samurai: +2 melee attack
    EffectCommand(4, 560, -1, 9, (4 * 256 + 2)),    # Elite Samurai: +2 melee attack
    EffectCommand(4, 291, -1, 8, (4 * 256 + 1)),    # Samurai: +1 melee armour
    EffectCommand(4, 560, -1, 8, (4 * 256 + 1)),    # Elite Samurai: +1 melee armour
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Folded Steel'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 500, 1),
    ResearchResourceCost(GOLD, 500, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Folded Steel is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Folded Steel"
8900 "Research Folded Steel"
28900 "Research <b>Folded Steel</b> (‹cost›)<br>\nSamurai, Elite Samurai: +2 melee attack, +1 melee armour"
17900 "Folded Steel: Samurai, Elite Samurai: +2 melee attack, +1 melee armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Japanese.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 27

> **They ask:** I want to make a new technology for the Seracen civ

**Vitruvius:** Gladly. Since the choice is mine, I give them **Furusiyya**: the art of the horseman, as the Mamelukes learned it. If you had something else in mind, say so, and I change it.

- Mameluke, Elite Mameluke: +15 hit points, +2 melee attack
- Castle, Imperial Age, 600 food and 450 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 28                 # Bimaristan, which only the Saracens have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Furusiyya', [
    EffectCommand(4, 282, -1, 0, 15.0),             # Mameluke: +15 hit points
    EffectCommand(4, 556, -1, 0, 15.0),             # Elite Mameluke: +15 hit points
    EffectCommand(4, 282, -1, 9, (4 * 256 + 2)),    # Mameluke: +2 melee attack
    EffectCommand(4, 556, -1, 9, (4 * 256 + 2)),    # Elite Mameluke: +2 melee attack
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Furusiyya'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 600, 1),
    ResearchResourceCost(GOLD, 450, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=CASTLE, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Furusiyya is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Furusiyya"
8900 "Research Furusiyya"
28900 "Research <b>Furusiyya</b> (‹cost›)<br>\nMameluke, Elite Mameluke: +15 hit points, +2 melee attack"
17900 "Furusiyya: Mameluke, Elite Mameluke: +15 hit points, +2 melee attack"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Saracens.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

[Next page](tech_v1_02.md)
