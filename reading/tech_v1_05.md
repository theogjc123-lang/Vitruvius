# New technologies: data mods, page 5 of 6

### 113

> **They ask:** I want a new technology for the Britons, "Village Butts": Longbowmen who shoot faster.

**Vitruvius:** **Village Butts**, practice every Sunday, by order of the king. First the effect, then the technology.

- Longbowman, Elite Longbowman: time between two attacks -10 percent
- Castle, Imperial Age, 600 wood and 400 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 3                 # Yeomen, which only the Britons have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Village Butts', [
    EffectCommand(5, 8, -1, 10, 0.9),               # Longbowman: time between two attacks -10 percent
    EffectCommand(5, 530, -1, 10, 0.9),             # Elite Longbowman: time between two attacks -10 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Village Butts'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 600, 1),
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
print('Village Butts is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Village Butts"
8900 "Research Village Butts"
28900 "Research <b>Village Butts</b> (<cost>)<br>\nLongbowman, Elite Longbowman: time between two attacks -10 percent"
17900 "Village Butts: Longbowman, Elite Longbowman: time between two attacks -10 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Britons.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Good, but make it half the price.

**Vitruvius:** Gladly. Replace the block with the costs:

```python
tech.resource_costs = (
    ResearchResourceCost(WOOD, 300, 1),
    ResearchResourceCost(GOLD, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
```

It always has three places; an empty one is `(-1, -1, 0)`.

---

### 114

> **They ask:** In my data mod Guard Tower should cost 100 food and 75 gold and take 25 seconds.

**Vitruvius:** Guard Tower is technology 140, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[140]          # Guard Tower
tech.resource_costs = (
    ResearchResourceCost(FOOD, 100, 1),
    ResearchResourceCost(GOLD, 75, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 25

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 115

> **They ask:** I want to make a new technology for the Vikings civ

**Vitruvius:** Here is a proposal: **Shield Wall**, shoulder to shoulder. Name, price and effect are easy to change afterwards.

- Berserk, Elite Berserk: +1 pierce armour
- Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +1 pierce armour
- Barracks, Castle Age, 300 food and 200 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 463                 # Chieftains, which only the Vikings have
CASTLE_AGE, BARRACKS = 102, 12
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Shield Wall', [
    EffectCommand(4, 692, -1, 8, (3 * 256 + 1)),    # Berserk: +1 pierce armour
    EffectCommand(4, 694, -1, 8, (3 * 256 + 1)),    # Elite Berserk: +1 pierce armour
    EffectCommand(4, 74, -1, 8, (3 * 256 + 1)),     # Militia: +1 pierce armour
    EffectCommand(4, 75, -1, 8, (3 * 256 + 1)),     # Man-at-Arms: +1 pierce armour
    EffectCommand(4, 77, -1, 8, (3 * 256 + 1)),     # Long Swordsman: +1 pierce armour
    EffectCommand(4, 473, -1, 8, (3 * 256 + 1)),    # Two-Handed Swordsman: +1 pierce armour
    EffectCommand(4, 567, -1, 8, (3 * 256 + 1)),    # Champion: +1 pierce armour
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Shield Wall'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 300, 1),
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
tech.research_locations = [ResearchLocation(location_id=BARRACKS, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Shield Wall is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Shield Wall"
8900 "Research Shield Wall"
28900 "Research <b>Shield Wall</b> (<cost>)<br>\nBerserk, Elite Berserk: +1 pierce armour; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +1 pierce armour"
17900 "Shield Wall: Berserk, Elite Berserk: +1 pierce armour; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +1 pierce armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Vikings.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 116

> **They ask:** I want a new technology for the Byzantines, "Strategikon": Cataphracts even better against infantry, and spearmen with 5 more HP.

**Vitruvius:** **Strategikon**, the old book on how to win. First the effect, then the technology.

- Cataphract, Elite Cataphract: +6 attack against infantry
- Spearman, Pikeman, Halberdier: +5 hit points
- Castle, Imperial Age, 600 food and 600 gold, 60 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 464                 # Greek Fire, which only the Byzantines have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Strategikon', [
    EffectCommand(4, 40, -1, 9, (1 * 256 + 6)),     # Cataphract: +6 attack against infantry
    EffectCommand(4, 553, -1, 9, (1 * 256 + 6)),    # Elite Cataphract: +6 attack against infantry
    EffectCommand(4, 93, -1, 0, 5.0),               # Spearman: +5 hit points
    EffectCommand(4, 358, -1, 0, 5.0),              # Pikeman: +5 hit points
    EffectCommand(4, 359, -1, 0, 5.0),              # Halberdier: +5 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Strategikon'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 600, 1),
    ResearchResourceCost(GOLD, 600, 1),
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
print('Strategikon is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Strategikon"
8900 "Research Strategikon"
28900 "Research <b>Strategikon</b> (<cost>)<br>\nCataphract, Elite Cataphract: +6 attack against infantry; Spearman, Pikeman, Halberdier: +5 hit points"
17900 "Strategikon: Cataphract, Elite Cataphract: +6 attack against infantry; Spearman, Pikeman, Halberdier: +5 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Byzantines.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** And if all civilizations should have it?

**Vitruvius:** One line, directly above `dat.techs.append(tech)`:

```python
tech.civ = -1                  # every civilization
```

`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.

---

### 117

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(1, 0, 1, -1, 300.0)`

**Vitruvius:** It gives the player 300 food, once. 1 is the resource command; the third number, 1, means "add". With 0 there it would **set** the food to 300.

---

### 118

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, -1, 12, 0, 10.0)`

**Vitruvius:** It gives all units of class 12, the cavalry, 10 more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.

---

### 119

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 39, -1, 8, 2059.0)`

**Vitruvius:** It gives the Cavalry Archer 11 more armour of class 8 (cavalry).

In the attributes 8 and 9 the last number holds two things at once: 2059 = 8 x 256 + 11.

---

### 120

> **They ask:** I want a new technology for the Portuguese, "School of Sagres": galleys with more HP and more sight.

**Vitruvius:** **School of Sagres**, pilots with charts. First the effect, then the technology.

- Galley, War Galley, Galleon: +2 line of sight, hit points +10 percent
- Dock, Castle Age, 400 wood and 200 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 572                 # Carrack, which only the Portuguese have
CASTLE_AGE, DOCK = 102, 45
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('School of Sagres', [
    EffectCommand(4, 539, -1, 1, 2.0),              # Galley: +2 line of sight
    EffectCommand(4, 21, -1, 1, 2.0),               # War Galley: +2 line of sight
    EffectCommand(4, 442, -1, 1, 2.0),              # Galleon: +2 line of sight
    EffectCommand(5, 539, -1, 0, 1.1),              # Galley: hit points +10 percent
    EffectCommand(5, 21, -1, 0, 1.1),               # War Galley: hit points +10 percent
    EffectCommand(5, 442, -1, 0, 1.1),              # Galleon: hit points +10 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'School of Sagres'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 400, 1),
    ResearchResourceCost(GOLD, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == DOCK}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == DOCK}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=DOCK, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('School of Sagres is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "School of Sagres"
8900 "Research School of Sagres"
28900 "Research <b>School of Sagres</b> (<cost>)<br>\nGalley, War Galley, Galleon: +2 line of sight, hit points +10 percent"
17900 "School of Sagres: Galley, War Galley, Galleon: +2 line of sight, hit points +10 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Portuguese.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Could my allies get the bonus too?

**Vitruvius:** Yes. Add 10 to the first number of each `EffectCommand`: 4 becomes 14 and 5 becomes 15. These are the same commands "for the team". You research it, and the allies have it as well.

```python
    EffectCommand(14, 539, -1, 1, 2.0),              # Galley: +2 line of sight
    EffectCommand(14, 21, -1, 1, 2.0),               # War Galley: +2 line of sight
    EffectCommand(14, 442, -1, 1, 2.0),              # Galleon: +2 line of sight
    EffectCommand(15, 539, -1, 0, 1.1),              # Galley: hit points +10 percent
    EffectCommand(15, 21, -1, 0, 1.1),               # War Galley: hit points +10 percent
    EffectCommand(15, 442, -1, 0, 1.1),              # Galleon: hit points +10 percent
```

An ally gains only if he has such units: these are Galley, War Galley and more.

---

### 121

> **They ask:** Nobody should be able to research Caravan in my mod.

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[48].research_locations:     # Caravan
    place.location_id = -1                     # no building offers it any more
dat.techs[48].effect_id = -1                     # and it does nothing, whatever happens

dat.save('changed.dat')
```

The second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 122

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(1, 2, 1, -1, 100.0)`

**Vitruvius:** It gives the player 100 stone, once. 1 is the resource command; the third number, 1, means "add". With 0 there it would **set** the stone to 100.

---

### 123

> **They ask:** What is the packed value for +20 attack of class 11 (buildings)?

**Vitruvius:** 2836.

The class times 256, plus the amount: 11 x 256 + 20 = 2836. In Python I would write it so that one can read it later: `(11 * 256 + 20)`.

---

### 124

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 82, -1, 0, 5.0)`

**Vitruvius:** It gives the Castle 5 more hit points. 4 means "add", 82 is the unit, 0 the hit points.

---

### 125

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 42, -1, 0, 5.0)`

**Vitruvius:** It gives the Trebuchet 5 more hit points. 4 means "add", 42 is the unit, 0 the hit points.

---

### 126

> **They ask:** I want a new technology for the Slavs, "Druzhina Oath": Boyars with 20 more HP.

**Vitruvius:** **Druzhina Oath**, the prince's own company. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Druzhina Oath"
8900 "Research Druzhina Oath"
28900 "Research <b>Druzhina Oath</b> (<cost>)<br>\nBoyar, Elite Boyar: +20 hit points"
17900 "Druzhina Oath: Boyar, Elite Boyar: +20 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Slavs.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** And if all civilizations should have it?

**Vitruvius:** One line, directly above `dat.techs.append(tech)`:

```python
tech.civ = -1                  # every civilization
```

`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.

---

### 127

> **They ask:** Change the price of Parthian Tactics to 50 food, 75 gold, research time 20 s. Python.

**Vitruvius:** Parthian Tactics is technology 436, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[436]          # Parthian Tactics
tech.resource_costs = (
    ResearchResourceCost(FOOD, 50, 1),
    ResearchResourceCost(GOLD, 75, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 20

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 128

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(1, 3, 1, -1, 500.0)`

**Vitruvius:** It gives the player 500 gold, once. 1 is the resource command; the third number, 1, means "add". With 0 there it would **set** the gold to 500.

---

### 129

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(5, 282, -1, 0, 0.8)`

**Vitruvius:** It multiplies the number of hit points of the Mameluke by 0.8, so it falls by 20 percent.

---

### 130

> **They ask:** I want a new technology for the Saracens, "Furusiyya": something that makes Mamelukes stronger.

**Vitruvius:** **Furusiyya**, the art of the horseman, as the Mamelukes learned it. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Furusiyya"
8900 "Research Furusiyya"
28900 "Research <b>Furusiyya</b> (<cost>)<br>\nMameluke, Elite Mameluke: +15 hit points, +2 melee attack"
17900 "Furusiyya: Mameluke, Elite Mameluke: +15 hit points, +2 melee attack"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Saracens.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Good, but make it half the price.

**Vitruvius:** Gladly. Replace the block with the costs:

```python
tech.resource_costs = (
    ResearchResourceCost(FOOD, 300, 1),
    ResearchResourceCost(GOLD, 225, 1),
    ResearchResourceCost(-1, -1, 0),
)
```

It always has three places; an empty one is `(-1, -1, 0)`.

---

### 131

> **They ask:** Should I use Advanced Genie Editor or Python for a new technology?

**Vitruvius:** For a single change that you want to **see**, the editor: it shows each entry with its name, and you learn how the file is built. For a mod you want to keep, Python: the script is at the same time the list of what you have done, and after an update of the game it runs again.

Many do both: look in the editor, write in Python.

---

### 132

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 235, -1, 0, 15.0)`

**Vitruvius:** It gives the Keep 15 more hit points. 4 means "add", 235 is the unit, 0 the hit points.

---

### 133

> **They ask:** What do I need to make a data mod?

**Vitruvius:** 1. A computer with the game, and a **copy** of `empires2_x2_p1.dat`. It lies in the game folder under `resources/_common/dat`.
2. Either Advanced Genie Editor, where you click through the entries, or Python with `pip install genieutils-py`.
3. A mod folder of your own under `mods/local`, in which the same folders stand as in the game.

I would take Python for anything you may want to do again. After an update of the game you run the script once more on the new data file, instead of clicking everything again.

---

### 134

> **They ask:** I want Malians to have a third unique technology.

**Vitruvius:** Gladly. Since the choice is mine, I give them **Gold of Bambuk**: there is enough of it. If you had something else in mind, say so, and I change it.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Gold of Bambuk"
8900 "Research Gold of Bambuk"
28900 "Research <b>Gold of Bambuk</b> (<cost>)<br>\nGbeto, Elite Gbeto: -10 gold cost"
17900 "Gold of Bambuk: Gbeto, Elite Gbeto: -10 gold cost"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Malians.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 135

> **They ask:** make me a new unique tech for Portuguese

**Vitruvius:** Here is a proposal: **School of Sagres**, pilots with charts. Name, price and effect are easy to change afterwards.

- Galley, War Galley, Galleon: +2 line of sight, hit points +10 percent
- Dock, Castle Age, 400 wood and 200 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 572                 # Carrack, which only the Portuguese have
CASTLE_AGE, DOCK = 102, 45
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('School of Sagres', [
    EffectCommand(4, 539, -1, 1, 2.0),              # Galley: +2 line of sight
    EffectCommand(4, 21, -1, 1, 2.0),               # War Galley: +2 line of sight
    EffectCommand(4, 442, -1, 1, 2.0),              # Galleon: +2 line of sight
    EffectCommand(5, 539, -1, 0, 1.1),              # Galley: hit points +10 percent
    EffectCommand(5, 21, -1, 0, 1.1),               # War Galley: hit points +10 percent
    EffectCommand(5, 442, -1, 0, 1.1),              # Galleon: hit points +10 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'School of Sagres'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 400, 1),
    ResearchResourceCost(GOLD, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == DOCK}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == DOCK}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=DOCK, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('School of Sagres is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "School of Sagres"
8900 "Research School of Sagres"
28900 "Research <b>School of Sagres</b> (<cost>)<br>\nGalley, War Galley, Galleon: +2 line of sight, hit points +10 percent"
17900 "School of Sagres: Galley, War Galley, Galleon: +2 line of sight, hit points +10 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Portuguese.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 136

> **They ask:** How do I remove Loom from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[22].research_locations:     # Loom
    place.location_id = -1                     # no building offers it any more
dat.techs[22].effect_id = -1                     # and it does nothing, whatever happens

dat.save('changed.dat')
```

The second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 137

> **They ask:** I want +2 melee attack in an effect command. What number goes into d?

**Vitruvius:** 1026.

The class times 256, plus the amount: 4 x 256 + 2 = 1026. In Python I would write it so that one can read it later: `(4 * 256 + 2)`.

---

### 138

> **They ask:** make me a new unique tech for Britons

**Vitruvius:** Here is a proposal: **Village Butts**, practice every Sunday, by order of the king. Name, price and effect are easy to change afterwards.

- Longbowman, Elite Longbowman: time between two attacks -10 percent
- Castle, Imperial Age, 600 wood and 400 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 3                 # Yeomen, which only the Britons have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Village Butts', [
    EffectCommand(5, 8, -1, 10, 0.9),               # Longbowman: time between two attacks -10 percent
    EffectCommand(5, 530, -1, 10, 0.9),             # Elite Longbowman: time between two attacks -10 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Village Butts'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 600, 1),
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
print('Village Butts is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Village Butts"
8900 "Research Village Butts"
28900 "Research <b>Village Butts</b> (<cost>)<br>\nLongbowman, Elite Longbowman: time between two attacks -10 percent"
17900 "Village Butts: Longbowman, Elite Longbowman: time between two attacks -10 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Britons.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 139

> **They ask:** I want a new technology for the Turks, "Corps of the Hearth": Janissaries with one more range.

**Vitruvius:** **Corps of the Hearth**, steady hands. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Corps of the Hearth"
8900 "Research Corps of the Hearth"
28900 "Research <b>Corps of the Hearth</b> (<cost>)<br>\nJanissary, Elite Janissary: +1 range"
17900 "Corps of the Hearth: Janissary, Elite Janissary: +1 range"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Turks.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Let it also give Monks 10 more hit points.

**Vitruvius:** One more line in the list of effects:

```python
    EffectCommand(4, 125, -1, 0, 10.0),             # Monk: +10 hit points
```

An effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.

---

### 140

> **They ask:** I want a new technology for the Vikings, "Shield Wall": infantry that stands arrows better.

**Vitruvius:** **Shield Wall**, shoulder to shoulder. First the effect, then the technology.

- Berserk, Elite Berserk: +1 pierce armour
- Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +1 pierce armour
- Barracks, Castle Age, 300 food and 200 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 463                 # Chieftains, which only the Vikings have
CASTLE_AGE, BARRACKS = 102, 12
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Shield Wall', [
    EffectCommand(4, 692, -1, 8, (3 * 256 + 1)),    # Berserk: +1 pierce armour
    EffectCommand(4, 694, -1, 8, (3 * 256 + 1)),    # Elite Berserk: +1 pierce armour
    EffectCommand(4, 74, -1, 8, (3 * 256 + 1)),     # Militia: +1 pierce armour
    EffectCommand(4, 75, -1, 8, (3 * 256 + 1)),     # Man-at-Arms: +1 pierce armour
    EffectCommand(4, 77, -1, 8, (3 * 256 + 1)),     # Long Swordsman: +1 pierce armour
    EffectCommand(4, 473, -1, 8, (3 * 256 + 1)),    # Two-Handed Swordsman: +1 pierce armour
    EffectCommand(4, 567, -1, 8, (3 * 256 + 1)),    # Champion: +1 pierce armour
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Shield Wall'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 300, 1),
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
tech.research_locations = [ResearchLocation(location_id=BARRACKS, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Shield Wall is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Shield Wall"
8900 "Research Shield Wall"
28900 "Research <b>Shield Wall</b> (<cost>)<br>\nBerserk, Elite Berserk: +1 pierce armour; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +1 pierce armour"
17900 "Shield Wall: Berserk, Elite Berserk: +1 pierce armour; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +1 pierce armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Vikings.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Could my allies get the bonus too?

**Vitruvius:** Yes. Add 10 to the first number of each `EffectCommand`: 4 becomes 14. These are the same commands "for the team". You research it, and the allies have it as well.

```python
    EffectCommand(14, 692, -1, 8, (3 * 256 + 1)),    # Berserk: +1 pierce armour
    EffectCommand(14, 694, -1, 8, (3 * 256 + 1)),    # Elite Berserk: +1 pierce armour
    EffectCommand(14, 74, -1, 8, (3 * 256 + 1)),     # Militia: +1 pierce armour
    EffectCommand(14, 75, -1, 8, (3 * 256 + 1)),     # Man-at-Arms: +1 pierce armour
    EffectCommand(14, 77, -1, 8, (3 * 256 + 1)),     # Long Swordsman: +1 pierce armour
    EffectCommand(14, 473, -1, 8, (3 * 256 + 1)),    # Two-Handed Swordsman: +1 pierce armour
    EffectCommand(14, 567, -1, 8, (3 * 256 + 1)),    # Champion: +1 pierce armour
```

An ally gains only if he has such units: these are Berserk, Elite Berserk and more.

---

### 141

> **They ask:** Portuguese data mod: galleys with more HP and more sight, as something you research in the Dock.

**Vitruvius:** **School of Sagres**, pilots with charts. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

- Galley, War Galley, Galleon: +2 line of sight, hit points +10 percent
- Dock, Castle Age, 400 wood and 200 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 572                 # Carrack, which only the Portuguese have
CASTLE_AGE, DOCK = 102, 45
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('School of Sagres', [
    EffectCommand(4, 539, -1, 1, 2.0),              # Galley: +2 line of sight
    EffectCommand(4, 21, -1, 1, 2.0),               # War Galley: +2 line of sight
    EffectCommand(4, 442, -1, 1, 2.0),              # Galleon: +2 line of sight
    EffectCommand(5, 539, -1, 0, 1.1),              # Galley: hit points +10 percent
    EffectCommand(5, 21, -1, 0, 1.1),               # War Galley: hit points +10 percent
    EffectCommand(5, 442, -1, 0, 1.1),              # Galleon: hit points +10 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'School of Sagres'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 400, 1),
    ResearchResourceCost(GOLD, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == DOCK}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == DOCK}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=DOCK, research_time=50, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('School of Sagres is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "School of Sagres"
8900 "Research School of Sagres"
28900 "Research <b>School of Sagres</b> (<cost>)<br>\nGalley, War Galley, Galleon: +2 line of sight, hit points +10 percent"
17900 "School of Sagres: Galley, War Galley, Galleon: +2 line of sight, hit points +10 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Portuguese.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 142

> **They ask:** How do I make a technology "Iron Wagons" that only the Koreans can research? It should give War Wagons with 2 more pierce armour.

**Vitruvius:** **Iron Wagons**, plates on the wood. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Iron Wagons"
8900 "Research Iron Wagons"
28900 "Research <b>Iron Wagons</b> (<cost>)<br>\nWar Wagon, Elite War Wagon: +2 pierce armour"
17900 "Iron Wagons: War Wagon, Elite War Wagon: +2 pierce armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Koreans.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 143

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(1, 0, 1, -1, 100.0)`

**Vitruvius:** It gives the player 100 food, once. 1 is the resource command; the third number, 1, means "add". With 0 there it would **set** the food to 100.

---

### 144

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, -1, 6, 0, 10.0)`

**Vitruvius:** It gives all units of class 6, the infantry, 10 more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.

---

[Next page](tech_v1_06.md)
