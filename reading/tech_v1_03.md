# New technologies: data mods, page 3 of 6

### 56

> **They ask:** Can you design a new technology for the Magyars? I have no idea yet what it should do.

**Vitruvius:** Here is a proposal: **Parthian Shot**, to flee, and to turn in the saddle. Name, price and effect are easy to change afterwards.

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

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Parthian Shot"
8900 "Research Parthian Shot"
28900 "Research <b>Parthian Shot</b> (‹cost›)<br>\nMagyar Huszar, Elite Magyar Huszar: +2 line of sight; Cavalry Archer, Heavy Cavalry Archer: speed +5 percent"
17900 "Parthian Shot: Magyar Huszar, Elite Magyar Huszar: +2 line of sight; Cavalry Archer, Heavy Cavalry Archer: speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Magyars.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 57

> **They ask:** I want a new technology for the Saracens, "House of Wisdom": one more range for trebuchets and mangonels.

**Vitruvius:** **House of Wisdom**, scholars who measure before they throw. First the effect, then the technology.

- Trebuchet (Packed), Trebuchet: +1 range
- Mangonel, Onager, Siege Onager: +1 range
- University, Imperial Age, 500 wood and 500 gold, 60 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 28                 # Bimaristan, which only the Saracens have
IMPERIAL_AGE, UNIVERSITY = 103, 209
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('House of Wisdom', [
    EffectCommand(4, 331, -1, 12, 1.0),             # Trebuchet (Packed): +1 range
    EffectCommand(4, 42, -1, 12, 1.0),              # Trebuchet: +1 range
    EffectCommand(4, 280, -1, 12, 1.0),             # Mangonel: +1 range
    EffectCommand(4, 550, -1, 12, 1.0),             # Onager: +1 range
    EffectCommand(4, 588, -1, 12, 1.0),             # Siege Onager: +1 range
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'House of Wisdom'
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
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == UNIVERSITY}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == UNIVERSITY}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=UNIVERSITY, research_time=60, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('House of Wisdom is technology', len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "House of Wisdom"
8900 "Research House of Wisdom"
28900 "Research <b>House of Wisdom</b> (‹cost›)<br>\nTrebuchet (Packed), Trebuchet: +1 range; Mangonel, Onager, Siege Onager: +1 range"
17900 "House of Wisdom: Trebuchet (Packed), Trebuchet: +1 range; Mangonel, Onager, Siege Onager: +1 range"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Saracens.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I have it in the Castle Age already?

**Vitruvius:** Yes. The ages are technologies too, and this is the one it waits for:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)     # Castle Age
```

Mind the balance: what is fair in the Imperial Age may decide the game one age earlier. I would make it a little weaker or dearer.

---

### 58

> **They ask:** Nobody should be able to research Masonry in my mod.

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

dat.techs[50].research_locations = []        # Masonry: no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 59

> **They ask:** I want a new technology for the Chinese, "Repeating Mechanism": Chu Ko Nu with a shorter pause between volleys.

**Vitruvius:** **Repeating Mechanism**, a smoother lever. First the effect, then the technology.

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

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Repeating Mechanism"
8900 "Research Repeating Mechanism"
28900 "Research <b>Repeating Mechanism</b> (‹cost›)<br>\nChu Ko Nu, Elite Chu Ko Nu: time between two attacks -15 percent"
17900 "Repeating Mechanism: Chu Ko Nu, Elite Chu Ko Nu: time between two attacks -15 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Chinese.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Good, but make it half the price.

**Vitruvius:** Gladly. Replace the block with the costs:

```python
tech.resource_costs = (
    ResearchResourceCost(WOOD, 250, 1),
    ResearchResourceCost(GOLD, 250, 1),
    ResearchResourceCost(-1, -1, 0),
)
```

It always has three places; an empty one is `(-1, -1, 0)`.

---

### 60

> **They ask:** I research my technology and it does something completely different from what I wrote.
>
> ```python
> tech = copy.deepcopy(dat.techs[28])
> tech.name = 'Furusiyya'
> dat.techs.append(tech)
> ```

**Vitruvius:** It is a copy of Bimaristan, and it still has the effect of Bimaristan. Give it your own:

```python
tech = copy.deepcopy(dat.techs[28])
tech.name = 'Furusiyya'
tech.effect_id = len(dat.effects) - 1     # the effect I have just added
dat.techs.append(tech)
```

---

### 61

> **They ask:** I want to make a new technology

**Vitruvius:** Gladly, and I need one thing from you: **for which civilization, or for all?**

If you already know what it should do, tell me that too. If not, I will propose something that fits them. The age, the price and the building we can settle afterwards.

---

### 62

> **They ask:** Ethiopians data mod: Shotel Warriors with 10 more HP, as something you research in the Castle.

**Vitruvius:** **Lion of Judah**, the banner goes before them. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 63

> **They ask:** I want Persians to have a third unique technology.

**Vitruvius:** Here is a proposal: **Royal Stables**, the king feeds them himself. Name, price and effect are easy to change afterwards.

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

### 64

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(14, -1, 0, 0, 10.0)`

**Vitruvius:** It gives all units of class 0, the foot archers of the whole team, 10 more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.

---

### 65

> **They ask:** What is the difference between an effect and a technology in the data file?

**Vitruvius:** The **effect** says what changes: "Mamelukes get 15 hit points". The **technology** says who may have it, where, in which age, for how much and how long, and it names its effect by number.

They are separate because not every effect is researched. Civilization bonuses and the technology trees are effects as well. For a new technology you need one of each, and you add the effect first, so that you know its number.

---

### 66

> **They ask:** Japanese data mod: better Samurai, attack and melee armour, as something you research in the Castle.

**Vitruvius:** **Folded Steel**, a blade beaten and folded many times. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 67

> **They ask:** I want Celts to have a third unique technology.

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Painted Warriors**, blue, loud and quick.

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

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Painted Warriors"
8900 "Research Painted Warriors"
28900 "Research <b>Painted Warriors</b> (‹cost›)<br>\nWoad Raider, Elite Woad Raider: +10 hit points, speed +5 percent"
17900 "Painted Warriors: Woad Raider, Elite Woad Raider: +10 hit points, speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Celts.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 68

> **They ask:** New tech for the Saracens please, called "Furusiyya": something that makes Mamelukes stronger.

**Vitruvius:** **Furusiyya**, the art of the horseman, as the Mamelukes learned it. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 69

> **They ask:** How strong should a new technology be?

**Vitruvius:** Compare it with one that exists. Counterweights costs 650 food and 500 gold and gives the trebuchets and mangonels 15 percent more attack, in the Imperial Age. Husbandry costs 150 food and makes riders 10 percent faster.

My rule: one clear thing, for one kind of unit, that one can feel but that does not decide the game alone. If you need the word "and" three times in its description, it is two technologies.

---

### 70

> **They ask:** I want -2 pierce attack in an effect command. What number goes into d?

**Vitruvius:** -770.

The class times 256, plus the amount: 3 x 256 + 2 = 770. For a loss the whole number is negative, not the amount alone. In Python I would write it so that one can read it later: `-(3 * 256 + 2)`.

---

### 71

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(5, 109, -1, 5, 0.8)`

**Vitruvius:** It multiplies the speed of the Town Center by 0.8, so it falls by 20 percent.

---

### 72

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(3, 291, 560, -1, 0.0)`

**Vitruvius:** It turns every Samurai into Elite Samurai, those on the map and those to come.

---

### 73

> **They ask:** Change the price of Wheelbarrow to 100 food, 75 gold, research time 30 s. Python.

**Vitruvius:** Wheelbarrow is technology 213, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[213]          # Wheelbarrow
tech.resource_costs = (
    ResearchResourceCost(FOOD, 100, 1),
    ResearchResourceCost(GOLD, 75, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 30

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 74

> **They ask:** New tech for the Huns please, called "Scourge": Tarkans that burn buildings faster.

**Vitruvius:** **Scourge**, where they ride, no house stands. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

### 75

> **They ask:** In my data mod Loom should cost 100 food and 100 gold and take 15 seconds.

**Vitruvius:** Loom is technology 22, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[22]          # Loom
tech.resource_costs = (
    ResearchResourceCost(FOOD, 100, 1),
    ResearchResourceCost(GOLD, 100, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 15

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 76

> **They ask:** I want a new technology for the Britons, "Sheriff's Watch": tougher towers that see farther.

**Vitruvius:** **Sheriff's Watch**, towers that see who comes. First the effect, then the technology.

- Watch Tower, Guard Tower, Keep: hit points +25 percent, +2 line of sight
- University, Castle Age, 200 wood and 200 stone, 45 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 3                 # Yeomen, which only the Britons have
CASTLE_AGE, UNIVERSITY = 102, 209
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect("Sheriff's Watch", [
    EffectCommand(5, 79, -1, 0, 1.25),              # Watch Tower: hit points +25 percent
    EffectCommand(5, 234, -1, 0, 1.25),             # Guard Tower: hit points +25 percent
    EffectCommand(5, 235, -1, 0, 1.25),             # Keep: hit points +25 percent
    EffectCommand(4, 79, -1, 1, 2.0),               # Watch Tower: +2 line of sight
    EffectCommand(4, 234, -1, 1, 2.0),              # Guard Tower: +2 line of sight
    EffectCommand(4, 235, -1, 1, 2.0),              # Keep: +2 line of sight
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = "Sheriff's Watch"
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(WOOD, 200, 1),
    ResearchResourceCost(STONE, 200, 1),
    ResearchResourceCost(-1, -1, 0),
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == UNIVERSITY}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == UNIVERSITY}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=UNIVERSITY, research_time=45, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print("Sheriff's Watch is technology", len(dat.techs) - 1)
```

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Sheriff's Watch"
8900 "Research Sheriff's Watch"
28900 "Research <b>Sheriff's Watch</b> (‹cost›)<br>\nWatch Tower, Guard Tower, Keep: hit points +25 percent, +2 line of sight"
17900 "Sheriff's Watch: Watch Tower, Guard Tower, Keep: hit points +25 percent, +2 line of sight"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Britons.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** And if all civilizations should have it?

**Vitruvius:** One line, directly above `dat.techs.append(tech)`:

```python
tech.civ = -1                  # every civilization
```

`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.

---

### 77

> **They ask:** I want +15 elephants attack in an effect command. What number goes into d?

**Vitruvius:** 1295.

The class times 256, plus the amount: 5 x 256 + 15 = 1295. In Python I would write it so that one can read it later: `(5 * 256 + 15)`.

---

### 78

> **They ask:** In my data mod Husbandry should cost 250 food and 100 gold and take 30 seconds.

**Vitruvius:** Husbandry is technology 39, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[39]          # Husbandry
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

### 79

> **They ask:** I want a new technology for the Romans, "Testudo": infantry with +2 pierce armour but 5 percent slower.

**Vitruvius:** **Testudo**, a roof of shields, and slower feet under it. First the effect, then the technology.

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

> **They ask:** Good, but make it half the price.

**Vitruvius:** Gladly. Replace the block with the costs:

```python
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 175, 1),
    ResearchResourceCost(-1, -1, 0),
)
```

It always has three places; an empty one is `(-1, -1, 0)`.

---

### 80

> **They ask:** I want +4 ships attack in an effect command. What number goes into d?

**Vitruvius:** 4100.

The class times 256, plus the amount: 16 x 256 + 4 = 4100. In Python I would write it so that one can read it later: `(16 * 256 + 4)`.

---

### 81

> **They ask:** In my data mod Masonry should cost 250 food and 25 gold and take 15 seconds.

**Vitruvius:** Masonry is technology 50, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[50]          # Masonry
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
    ResearchResourceCost(GOLD, 25, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 15

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 82

> **They ask:** make me a new unique tech for Aztecs

**Vitruvius:** Gladly. Since the choice is mine, I give them **Flower War**: a war for captives, not for land. If you had something else in mind, say so, and I change it.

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

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Flower War"
8900 "Research Flower War"
28900 "Research <b>Flower War</b> (‹cost›)<br>\nJaguar Warrior, Elite Jaguar Warrior: +3 attack against infantry"
17900 "Flower War: Jaguar Warrior, Elite Jaguar Warrior: +3 attack against infantry"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Aztecs.
3. Everyone in a multiplayer game needs the same mod.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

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

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Quetzal Feathers"
8900 "Research Quetzal Feathers"
28900 "Research <b>Quetzal Feathers</b> (‹cost›)<br>\nPlumed Archer, Elite Plumed Archer: speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points"
17900 "Quetzal Feathers: Plumed Archer, Elite Plumed Archer: speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior: +5 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Mayans.
3. Everyone in a multiplayer game needs the same mod.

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

**Where things go.** Make a mod folder of your own in `mods/local` and put into it:

- `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "The Great Hunt"
8900 "Research The Great Hunt"
28900 "Research <b>The Great Hunt</b> (‹cost›)<br>\nMangudai, Elite Mangudai: +2 line of sight, +2 attack against siege units"
17900 "The Great Hunt: Mangudai, Elite Mangudai: +2 line of sight, +2 attack against siege units"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Mongols.
3. Everyone in a multiplayer game needs the same mod.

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

[Next page](tech_v1_04.md)
