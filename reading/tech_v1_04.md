# New technologies: data mods, page 4 of 6

### 83

> **They ask:** How do I add a new technology for the Mayans?

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Quetzal Feathers**, light as their crest.

- Plumed Archer, Elite Plumed Archer: speed +5 percent
- Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points
- Castle, Castle Age, 300 food and 300 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 485                 # Hul'che Javelineers, which only the Mayans have
CASTLE_AGE, CASTLE = 102, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Quetzal Feathers', [
    EffectCommand(5, 763, -1, 5, 1.05),             # Plumed Archer: speed +5 percent
    EffectCommand(5, 765, -1, 5, 1.05),             # Elite Plumed Archer: speed +5 percent
    EffectCommand(4, 751, -1, 0, 5.0),              # Eagle Scout: +5 hit points
    EffectCommand(4, 753, -1, 0, 5.0),              # Eagle Warrior: +5 hit points
    EffectCommand(4, 752, -1, 0, 5.0),              # Elite Eagle Warrior: +5 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Quetzal Feathers'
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
print('Quetzal Feathers is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Quetzal Feathers"
8900 "Research Quetzal Feathers"
28900 "Research <b>Quetzal Feathers</b> (<cost>)<br>\nPlumed Archer, Elite Plumed Archer: speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points"
17900 "Quetzal Feathers: Plumed Archer, Elite Plumed Archer: speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Mayans.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 84

> **They ask:** I want a new technology for the Mongols, "The Great Hunt": Mangudai with +2 against siege units and more sight.

**Vitruvius:** **The Great Hunt**, the hunt is a school of war. First the effect, then the technology.

- Mangudai, Elite Mangudai: +2 line of sight, +2 attack against siege units
- Castle, Imperial Age, 500 food and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 487                 # Nomads, which only the Mongols have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('The Great Hunt', [
    EffectCommand(4, 11, -1, 1, 2.0),               # Mangudai: +2 line of sight
    EffectCommand(4, 561, -1, 1, 2.0),              # Elite Mangudai: +2 line of sight
    EffectCommand(4, 11, -1, 9, (20 * 256 + 2)),    # Mangudai: +2 attack against siege units
    EffectCommand(4, 561, -1, 9, (20 * 256 + 2)),   # Elite Mangudai: +2 attack against siege units
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'The Great Hunt'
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
print('The Great Hunt is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "The Great Hunt"
8900 "Research The Great Hunt"
28900 "Research <b>The Great Hunt</b> (<cost>)<br>\nMangudai, Elite Mangudai: +2 line of sight, +2 attack against siege units"
17900 "The Great Hunt: Mangudai, Elite Mangudai: +2 line of sight, +2 attack against siege units"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Mongols.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Good, but make it half the price.

**Vitruvius:** Gladly. Replace the block with the costs:

```python
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 250, 1),
    ResearchResourceCost(-1, -1, 0),
)
```

It always has three places; an empty one is `(-1, -1, 0)`.

---

### 85

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(2, 79, 1, -1, 0.0)`

**Vitruvius:** It makes the Watch Tower available. Type 2 switches a unit on (1) or off (0).

---

### 86

> **They ask:** Can I put my data mod into a random map?

**Vitruvius:** No, they are two different things. The map is an `.rms` file, which the host sends to everyone. A data mod changes the data file, and every player must have it installed and switched on before the game.

You can build a map **for** your mod, and say so in its name. But ask yourself first whether you need the mod: prices, hit points, starting goods and much else can be changed from the map script itself.

---

### 87

> **They ask:** Can one technology require another one of mine?

**Vitruvius:** Yes. Put the number of the first into the list of the second:

```python
first_number = len(dat.techs)
dat.techs.append(first)

second.required_techs = (first_number, 103, -1, -1, -1, -1)     # the first one and the Imperial Age
second.required_tech_count = 2
dat.techs.append(second)
```

There are six places. The count says how many of them must be done, so with a count of 1 **either** would be enough. That is useful too.

---

### 88

> **They ask:** I want to make a new technology for the Koreans civ

**Vitruvius:** Here is a proposal: **Iron Wagons**, plates on the wood. Name, price and effect are easy to change afterwards.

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

### 89

> **They ask:** New tech for the Spanish please, called "Tercio": Conquistadors with 2 more melee armour.

**Vitruvius:** **Tercio**, pike and shot together. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

- Conquistador, Elite Conquistador: +2 melee armour
- Castle, Imperial Age, 500 food and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 492                 # Inquisition, which only the Spanish have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Tercio', [
    EffectCommand(4, 771, -1, 8, (4 * 256 + 2)),    # Conquistador: +2 melee armour
    EffectCommand(4, 773, -1, 8, (4 * 256 + 2)),    # Elite Conquistador: +2 melee armour
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Tercio'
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
print('Tercio is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Tercio"
8900 "Research Tercio"
28900 "Research <b>Tercio</b> (<cost>)<br>\nConquistador, Elite Conquistador: +2 melee armour"
17900 "Tercio: Conquistador, Elite Conquistador: +2 melee armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Spanish.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 90

> **They ask:** How do I remove Forging from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[67].research_locations:     # Forging
    place.location_id = -1                     # no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 91

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(13, 239, 558, -1, 0.0)`

**Vitruvius:** It turns every War Elephant of the whole team into Elite War Elephant, those on the map and those to come.

---

### 92

> **They ask:** Change the price of Forging to 250 food, 100 gold, research time 15 s. Python.

**Vitruvius:** Forging is technology 67, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[67]          # Forging
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 100, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 15

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 93

> **They ask:** Instead of 15 more HP my Mameluke has 15 HP in all and dies at once.
>
> ```python
> EffectCommand(0, 282, -1, 0, 15.0)
> ```

**Vitruvius:** The first number says what is done: 0 **sets** the value, 4 **adds** to it, 5 **multiplies** it. You have set it to 15:

```python
EffectCommand(4, 282, -1, 0, 15.0)
```

---

### 94

> **They ask:** I want a new technology for the Aztecs, "Flower War": Jaguar Warriors with +3 against infantry.

**Vitruvius:** **Flower War**, a war for captives, not for land. First the effect, then the technology.

- Jaguar Warrior, Elite Jaguar Warrior: +3 attack against infantry
- Castle, Castle Age, 300 food and 250 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 460                 # Atlatl, which only the Aztecs have
CASTLE_AGE, CASTLE = 102, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Flower War', [
    EffectCommand(4, 725, -1, 9, (1 * 256 + 3)),    # Jaguar Warrior: +3 attack against infantry
    EffectCommand(4, 726, -1, 9, (1 * 256 + 3)),    # Elite Jaguar Warrior: +3 attack against infantry
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Flower War'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 300, 1),
    ResearchResourceCost(GOLD, 250, 1),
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
print('Flower War is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Flower War"
8900 "Research Flower War"
28900 "Research <b>Flower War</b> (<cost>)<br>\nJaguar Warrior, Elite Jaguar Warrior: +3 attack against infantry"
17900 "Flower War: Jaguar Warrior, Elite Jaguar Warrior: +3 attack against infantry"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Aztecs.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Good, but make it half the price.

**Vitruvius:** Gladly. Replace the block with the costs:

```python
tech.resource_costs = (
    ResearchResourceCost(FOOD, 150, 1),
    ResearchResourceCost(GOLD, 125, 1),
    ResearchResourceCost(-1, -1, 0),
)
```

It always has three places; an empty one is `(-1, -1, 0)`.

---

### 95

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 282, -1, 0, 20.0)`

**Vitruvius:** It gives the Mameluke 20 more hit points. 4 means "add", 282 is the unit, 0 the hit points.

---

### 96

> **They ask:** I want a new technology for the Mayans, "Quetzal Feathers": Plumed Archers and Eagles that are a bit better.

**Vitruvius:** **Quetzal Feathers**, light as their crest. First the effect, then the technology.

- Plumed Archer, Elite Plumed Archer: speed +5 percent
- Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points
- Castle, Castle Age, 300 food and 300 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 485                 # Hul'che Javelineers, which only the Mayans have
CASTLE_AGE, CASTLE = 102, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Quetzal Feathers', [
    EffectCommand(5, 763, -1, 5, 1.05),             # Plumed Archer: speed +5 percent
    EffectCommand(5, 765, -1, 5, 1.05),             # Elite Plumed Archer: speed +5 percent
    EffectCommand(4, 751, -1, 0, 5.0),              # Eagle Scout: +5 hit points
    EffectCommand(4, 753, -1, 0, 5.0),              # Eagle Warrior: +5 hit points
    EffectCommand(4, 752, -1, 0, 5.0),              # Elite Eagle Warrior: +5 hit points
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Quetzal Feathers'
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
print('Quetzal Feathers is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Quetzal Feathers"
8900 "Research Quetzal Feathers"
28900 "Research <b>Quetzal Feathers</b> (<cost>)<br>\nPlumed Archer, Elite Plumed Archer: speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points"
17900 "Quetzal Feathers: Plumed Archer, Elite Plumed Archer: speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Mayans.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** And if all civilizations should have it?

**Vitruvius:** One line, directly above `dat.techs.append(tech)`:

```python
tech.civ = -1                  # every civilization
```

`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.

---

### 97

> **They ask:** What is the packed value for +10 attack of class 8 (cavalry)?

**Vitruvius:** 2058.

The class times 256, plus the amount: 8 x 256 + 10 = 2058. In Python I would write it so that one can read it later: `(8 * 256 + 10)`.

---

### 98

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(5, 75, -1, 5, 1.1)`

**Vitruvius:** It multiplies the speed of the Man-at-Arms by 1.1, so it grows by 10 percent.

---

### 99

> **They ask:** I want a new technology for the Persians, "Royal Stables": cheaper and faster War Elephants.

**Vitruvius:** **Royal Stables**, the king feeds them himself. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Royal Stables"
8900 "Research Royal Stables"
28900 "Research <b>Royal Stables</b> (<cost>)<br>\nWar Elephant, Elite War Elephant: speed +15 percent, -30 food cost"
17900 "Royal Stables: War Elephant, Elite War Elephant: speed +15 percent, -30 food cost"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Persians.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I have it in the Castle Age already?

**Vitruvius:** Yes. The ages are technologies too, and this is the one it waits for:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)     # Castle Age
```

Mind the balance: what is fair in the Imperial Age may decide the game one age earlier. I would make it a little weaker or dearer.

---

### 100

> **They ask:** Change the price of Ballistics to 50 food, 75 gold, research time 15 s. Python.

**Vitruvius:** Ballistics is technology 93, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[93]          # Ballistics
tech.resource_costs = (
    ResearchResourceCost(FOOD, 50, 1),
    ResearchResourceCost(GOLD, 75, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 15

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 101

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(1, 1, 1, -1, 300.0)`

**Vitruvius:** It gives the player 300 wood, once. 1 is the resource command; the third number, 1, means "add". With 0 there it would **set** the wood to 300.

---

### 102

> **They ask:** I want a new technology for the Romans, "Marius' Mules": faster infantry and tougher Centurions.

**Vitruvius:** **Marius' Mules**, every man carries his own baggage. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Marius' Mules"
8900 "Research Marius' Mules"
28900 "Research <b>Marius' Mules</b> (<cost>)<br>\nCenturion, Elite Centurion: +15 hit points; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: speed +5 percent"
17900 "Marius' Mules: Centurion, Elite Centurion: +15 hit points; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Romans.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Could my allies get the bonus too?

**Vitruvius:** Yes. Add 10 to the first number of each `EffectCommand`: 4 becomes 14 and 5 becomes 15. These are the same commands "for the team". You research it, and the allies have it as well.

```python
    EffectCommand(14, 1790, -1, 0, 15.0),            # Centurion: +15 hit points
    EffectCommand(14, 1792, -1, 0, 15.0),            # Elite Centurion: +15 hit points
    EffectCommand(15, 74, -1, 5, 1.05),              # Militia: speed +5 percent
    EffectCommand(15, 75, -1, 5, 1.05),              # Man-at-Arms: speed +5 percent
    EffectCommand(15, 77, -1, 5, 1.05),              # Long Swordsman: speed +5 percent
    EffectCommand(15, 473, -1, 5, 1.05),             # Two-Handed Swordsman: speed +5 percent
    EffectCommand(15, 567, -1, 5, 1.05),             # Champion: speed +5 percent
```

An ally gains only if he has such units: these are Centurion, Elite Centurion and more.

---

### 103

> **They ask:** Will my data mod work after the next game update?

**Vitruvius:** The game switches mods off after an update, so you must at least switch it on again. And it carries the **old** data file, with the old prices and without what is new. That can go wrong quietly, or loudly.

So keep the script, not only the result. After each update: copy the new `empires2_x2_p1.dat`, run the script again, test, publish. If the script finds things by their number, look whether the numbers still name the same things; print the names.

---

### 104

> **They ask:** I want a new technology for the Huns, "Scourge": Tarkans that burn buildings faster.

**Vitruvius:** **Scourge**, where they ride, no house stands. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Scourge"
8900 "Research Scourge"
28900 "Research <b>Scourge</b> (<cost>)<br>\nTarkan, Elite Tarkan: +5 attack against buildings, speed +5 percent"
17900 "Scourge: Tarkan, Elite Tarkan: +5 attack against buildings, speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Huns.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I have it in the Castle Age already?

**Vitruvius:** Yes. The ages are technologies too, and this is the one it waits for:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)     # Castle Age
```

Mind the balance: what is fair in the Imperial Age may decide the game one age earlier. I would make it a little weaker or dearer.

---

### 105

> **They ask:** How do I make a technology "Gold of Bambuk" that only the Malians can research? It should give Gbetos that cost 10 gold less.

**Vitruvius:** **Gold of Bambuk**, there is enough of it. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 106

> **They ask:** I want a new technology for the Celts, "Painted Warriors": Woad Raiders with 10 more HP and a little more speed.

**Vitruvius:** **Painted Warriors**, blue, loud and quick. First the effect, then the technology.

- Woad Raider, Elite Woad Raider: +10 hit points, speed +5 percent
- Castle, Castle Age, 350 food and 150 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 482                 # Stronghold, which only the Celts have
CASTLE_AGE, CASTLE = 102, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Painted Warriors', [
    EffectCommand(4, 232, -1, 0, 10.0),             # Woad Raider: +10 hit points
    EffectCommand(4, 534, -1, 0, 10.0),             # Elite Woad Raider: +10 hit points
    EffectCommand(5, 232, -1, 5, 1.05),             # Woad Raider: speed +5 percent
    EffectCommand(5, 534, -1, 5, 1.05),             # Elite Woad Raider: speed +5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Painted Warriors'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 350, 1),
    ResearchResourceCost(GOLD, 150, 1),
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
print('Painted Warriors is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Painted Warriors"
8900 "Research Painted Warriors"
28900 "Research <b>Painted Warriors</b> (<cost>)<br>\nWoad Raider, Elite Woad Raider: +10 hit points, speed +5 percent"
17900 "Painted Warriors: Woad Raider, Elite Woad Raider: +10 hit points, speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Celts.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** And if all civilizations should have it?

**Vitruvius:** One line, directly above `dat.techs.append(tech)`:

```python
tech.civ = -1                  # every civilization
```

`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.

---

### 107

> **They ask:** I want Slavs to have a third unique technology.

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Druzhina Oath**, the prince's own company.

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

---

### 108

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, -1, 18, 0, 10.0)`

**Vitruvius:** It gives all units of class 18, the monks, 10 more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.

---

### 109

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(5, 553, -1, 0, 1.15)`

**Vitruvius:** It multiplies the number of hit points of the Elite Cataphract by 1.15, so it grows by 15 percent.

---

### 110

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(14, 557, -1, 0, 20.0)`

**Vitruvius:** It gives the Elite Janissary of the whole team 20 more hit points. 14 means "add" for the team, 557 is the unit, 0 the hit points.

---

### 111

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(3, 281, 531, -1, 0.0)`

**Vitruvius:** It turns every Throwing Axeman into Elite Throwing Axeman, those on the map and those to come.

---

### 112

> **They ask:** Nobody should be able to research Wheelbarrow in my mod.

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[213].research_locations:     # Wheelbarrow
    place.location_id = -1                     # no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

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

[Next page](tech_v1_05.md)
