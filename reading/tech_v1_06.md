# New technologies: data mods, page 6 of 6

### 145

> **They ask:** How do I remove Guard Tower from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[140].research_locations:     # Guard Tower
    place.location_id = -1                     # no building offers it any more
dat.techs[140].effect_id = -1                     # and it does nothing, whatever happens

dat.save('changed.dat')
```

The second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 146

> **They ask:** How do I remove Husbandry from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[39].research_locations:     # Husbandry
    place.location_id = -1                     # no building offers it any more
dat.techs[39].effect_id = -1                     # and it does nothing, whatever happens

dat.save('changed.dat')
```

The second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 147

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 869, -1, 0, 20.0)`

**Vitruvius:** It gives the Magyar Huszar 20 more hit points. 4 means "add", 869 is the unit, 0 the hit points.

---

### 148

> **They ask:** Nobody should be able to research Town Watch in my mod.

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[8].research_locations:     # Town Watch
    place.location_id = -1                     # no building offers it any more
dat.techs[8].effect_id = -1                     # and it does nothing, whatever happens

dat.save('changed.dat')
```

The second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 149

> **They ask:** I want a new technology for the Britons: Longbowmen who shoot faster.

**Vitruvius:** **Village Butts**, practice every Sunday, by order of the king. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 150

> **They ask:** Can I make a new technology without a data mod, only with a random map script or a scenario?

**Vitruvius:** Not a wholly new one, but you can dress up a **blank** one. The data file of DE holds many unused technologies called "New Research", without any effect, for example number 73.

**In a scenario**, triggers can give it a face: `Change Technology Name`, `Change Technology Description`, `Change Technology Icon` and `Change Research Location`. Then a trigger with the condition `Research Technology` waits for it and does what you want, for example `Modify Attribute` on the Mamelukes. The editor does not show these blank ones in its list, so write the triggers with AoE2ScenarioParser in Python. The adex tools of Anton Yashchenko work this way.

**In a random map**, `effect_amount MODIFY_TECH` and XS with `cModifyTech` know `ATTR_SET_LOCATION`, `ATTR_SET_BUTTON`, `ATTR_SET_ICON` and `ATTR_SET_NAME` (in XS `cAttrSetLocation` and so on). The name there is the number of a text that the game already has.

**The price is the weak point.** In a scenario, `Change Technology Cost` lets you choose the goods and the amounts, but the modders' guide knows two bugs there: the price changes for all players, and you must first set the old costs to -1. In XS, the guide says, you can change only the amounts of goods that a technology already costs, and a blank one costs nothing. So try the price first, before you build on it.

With a data mod you have none of these limits, but everyone must install it. I have not tried the blank ones in the game myself.

---

### 151

> **They ask:** I want a new technology for the Magyars, "Parthian Shot": faster Cavalry Archers, and Magyar Huszars that see farther.

**Vitruvius:** **Parthian Shot**, to flee, and to turn in the saddle. First the effect, then the technology.

- Magyar Huszar, Elite Magyar Huszar: +2 line of sight
- Cavalry Archer, Heavy Cavalry Archer: speed +5 percent
- Castle, Imperial Age, 400 food and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 514                 # Corvinian Army, which only the Magyars have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Parthian Shot', [
    EffectCommand(4, 869, -1, 1, 2.0),              # Magyar Huszar: +2 line of sight
    EffectCommand(4, 871, -1, 1, 2.0),              # Elite Magyar Huszar: +2 line of sight
    EffectCommand(5, 39, -1, 5, 1.05),              # Cavalry Archer: speed +5 percent
    EffectCommand(5, 474, -1, 5, 1.05),             # Heavy Cavalry Archer: speed +5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Parthian Shot'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 400, 1),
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
print('Parthian Shot is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Parthian Shot"
8900 "Research Parthian Shot"
28900 "Research <b>Parthian Shot</b> (<cost>)<br>\nMagyar Huszar, Elite Magyar Huszar: +2 line of sight; Cavalry Archer, Heavy Cavalry Archer: speed +5 percent"
17900 "Parthian Shot: Magyar Huszar, Elite Magyar Huszar: +2 line of sight; Cavalry Archer, Heavy Cavalry Archer: speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Magyars.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I have it in the Castle Age already?

**Vitruvius:** Yes. The ages are technologies too, and this is the one it waits for:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)     # Castle Age
```

Mind the balance: what is fair in the Imperial Age may decide the game one age earlier. I would make it a little weaker or dearer.

---

### 152

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, -1, 0, 0, 15.0)`

**Vitruvius:** It gives all units of class 0, the foot archers, 15 more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.

---

### 153

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, -1, 0, 0, 10.0)`

**Vitruvius:** It gives all units of class 0, the foot archers, 10 more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.

---

### 154

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(13, 1013, 1015, -1, 0.0)`

**Vitruvius:** It turns every Gbeto of the whole team into Elite Gbeto, those on the map and those to come.

---

### 155

> **They ask:** How do I remove Parthian Tactics from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[436].research_locations:     # Parthian Tactics
    place.location_id = -1                     # no building offers it any more
dat.techs[436].effect_id = -1                     # and it does nothing, whatever happens

dat.save('changed.dat')
```

The second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 156

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 448, -1, 8, 1034.0)`

**Vitruvius:** It gives the Scout Cavalry 10 more armour of class 4 (melee).

In the attributes 8 and 9 the last number holds two things at once: 1034 = 4 x 256 + 10.

---

### 157

> **They ask:** Change the price of Caravan to 250 food, 50 gold, research time 15 s. Python.

**Vitruvius:** Caravan is technology 48, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[48]          # Caravan
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 50, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 15

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 158

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(4, 125, -1, 8, 772.0)`

**Vitruvius:** It gives the Monk 4 more armour of class 3 (pierce).

In the attributes 8 and 9 the last number holds two things at once: 772 = 3 x 256 + 4.

---

### 159

> **They ask:** New tech for the Mayans please, called "Quetzal Feathers": Plumed Archers and Eagles that are a bit better.

**Vitruvius:** **Quetzal Feathers**, light as their crest. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 160

> **They ask:** I want -1 melee attack in an effect command. What number goes into d?

**Vitruvius:** -1025.

The class times 256, plus the amount: 4 x 256 + 1 = 1025. For a loss the whole number is negative, not the amount alone. In Python I would write it so that one can read it later: `-(4 * 256 + 1)`.

---

### 161

> **They ask:** I want to make a new technology for the Goths civ

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Spoils of Rome**, they know where the gold lies.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Spoils of Rome"
8900 "Research Spoils of Rome"
28900 "Research <b>Spoils of Rome</b> (<cost>)<br>\nHuskarl, Elite Huskarl: +4 attack against buildings; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 attack against buildings"
17900 "Spoils of Rome: Huskarl, Elite Huskarl: +4 attack against buildings; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion: +2 attack against buildings"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Goths.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 162

> **They ask:** My new technology has no name in the game, the button is there but the text is empty or wrong.

**Vitruvius:** The name in `tech.name` is only for us modders. The player sees the text whose **number** stands in `language_dll_name`, and that text belongs into a mod of its own beside the data mod, in `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`:

```text
7900 "Furusiyya"
8900 "Research Furusiyya"
28900 "Research <b>Furusiyya</b> (<cost>)<br>\nMamelukes have 15 more hit points."
```

Take care with the help text: in the data file stands 107900, in the text file 28900. It is always 79000 less. The technology tree text is 157900 in the data file and 17900 in the text file.

The `en` in that path stands for English. For players in other languages I would expect the same file to be needed in their folder, but I have not been able to check it.

---

### 163

> **They ask:** I want a new technology for the Teutons, "Rule of the Order": faster Teutonic Knights.

**Vitruvius:** **Rule of the Order**, the slow march, a little less slow. First the effect, then the technology.

- Teutonic Knight, Elite Teutonic Knight: speed +10 percent
- Castle, Imperial Age, 500 food and 600 gold, 60 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 489                 # Ironclad, which only the Teutons have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Rule of the Order', [
    EffectCommand(5, 25, -1, 5, 1.1),               # Teutonic Knight: speed +10 percent
    EffectCommand(5, 554, -1, 5, 1.1),              # Elite Teutonic Knight: speed +10 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Rule of the Order'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (IMPERIAL_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 500, 1),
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
print('Rule of the Order is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Rule of the Order"
8900 "Research Rule of the Order"
28900 "Research <b>Rule of the Order</b> (<cost>)<br>\nTeutonic Knight, Elite Teutonic Knight: speed +10 percent"
17900 "Rule of the Order: Teutonic Knight, Elite Teutonic Knight: speed +10 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Teutons.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Let it also give Monks 10 more hit points.

**Vitruvius:** One more line in the list of effects:

```python
    EffectCommand(4, 125, -1, 0, 10.0),             # Monk: +10 hit points
```

An effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.

---

### 164

> **They ask:** Only the normal Mameluke gets the 15 HP. As soon as I upgrade to Elite the bonus is gone.
>
> ```python
> EffectCommand(4, 282, -1, 0, 15.0)
> ```

**Vitruvius:** The Elite Mameluke is a unit of its own, number 556. An effect reaches only the units it names, so name both:

```python
EffectCommand(4, 282, -1, 0, 15.0),    # Mameluke
EffectCommand(4, 556, -1, 0, 15.0),    # Elite Mameluke
```

---

### 165

> **They ask:** I want a new technology for the Spanish, "Tercio": Conquistadors with 2 more melee armour.

**Vitruvius:** **Tercio**, pike and shot together. First the effect, then the technology.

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

> **They ask:** Let it also give Monks 10 more hit points.

**Vitruvius:** One more line in the list of effects:

```python
    EffectCommand(4, 125, -1, 0, 10.0),             # Monk: +10 hit points
```

An effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.

---

### 166

> **They ask:** In my data mod Counterweights should cost 50 food and 100 gold and take 25 seconds.

**Vitruvius:** Counterweights is technology 454, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[454]          # Counterweights
tech.resource_costs = (
    ResearchResourceCost(FOOD, 50, 1),
    ResearchResourceCost(GOLD, 100, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 25

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 167

> **They ask:** I want Italians to have a third unique technology.

**Vitruvius:** Gladly. Since the choice is mine, I give them **Banco di San Giorgio**: merchants who can pay for guards. If you had something else in mind, say so, and I change it.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Banco di San Giorgio"
8900 "Research Banco di San Giorgio"
28900 "Research <b>Banco di San Giorgio</b> (<cost>)<br>\nTrade Cart (Empty), Trade Cart (Full): speed +10 percent, +50 hit points"
17900 "Banco di San Giorgio: Trade Cart (Empty), Trade Cart (Full): speed +10 percent, +50 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Italians.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 168

> **They ask:** In my data mod Town Watch should cost 250 food and 75 gold and take 30 seconds.

**Vitruvius:** Town Watch is technology 8, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[8]          # Town Watch
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 75, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 30

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 169

> **They ask:** New tech for the Vikings please, called "Shield Wall": infantry that stands arrows better.

**Vitruvius:** **Shield Wall**, shoulder to shoulder. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 170

> **They ask:** New tech for the Mongols please, called "The Great Hunt": Mangudai with +2 against siege units and more sight.

**Vitruvius:** **The Great Hunt**, the hunt is a school of war. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

---

### 171

> **They ask:** I want to make a new technology for the Chinese civ

**Vitruvius:** Here is a proposal: **Repeating Mechanism**, a smoother lever. Name, price and effect are easy to change afterwards.

- Chu Ko Nu, Elite Chu Ko Nu: time between two attacks -15 percent
- Castle, Imperial Age, 500 wood and 500 gold, 50 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 462                 # Great Wall, which only the Chinese have
IMPERIAL_AGE, CASTLE = 103, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Repeating Mechanism', [
    EffectCommand(5, 73, -1, 10, 0.85),             # Chu Ko Nu: time between two attacks -15 percent
    EffectCommand(5, 559, -1, 10, 0.85),            # Elite Chu Ko Nu: time between two attacks -15 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Repeating Mechanism'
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
print('Repeating Mechanism is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Repeating Mechanism"
8900 "Research Repeating Mechanism"
28900 "Research <b>Repeating Mechanism</b> (<cost>)<br>\nChu Ko Nu, Elite Chu Ko Nu: time between two attacks -15 percent"
17900 "Repeating Mechanism: Chu Ko Nu, Elite Chu Ko Nu: time between two attacks -15 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Chinese.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

[Back to the list](README.md)
