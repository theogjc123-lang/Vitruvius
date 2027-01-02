# New technologies: data mods, page 2 of 6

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

---

### 28

> **They ask:** make me a new unique tech for Mongols

**Vitruvius:** Gladly. Since the choice is mine, I give them **The Great Hunt**: the hunt is a school of war. If you had something else in mind, say so, and I change it.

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

### 29

> **They ask:** I want a new technology for the Japanese, "Folded Steel": better Samurai, attack and melee armour.

**Vitruvius:** **Folded Steel**, a blade beaten and folded many times. First the effect, then the technology.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Folded Steel"
8900 "Research Folded Steel"
28900 "Research <b>Folded Steel</b> (<cost>)<br>\nSamurai, Elite Samurai: +2 melee attack, +1 melee armour"
17900 "Folded Steel: Samurai, Elite Samurai: +2 melee attack, +1 melee armour"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Japanese.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Could my allies get the bonus too?

**Vitruvius:** Yes. Add 10 to the first number of each `EffectCommand`: 4 becomes 14. These are the same commands "for the team". You research it, and the allies have it as well.

```python
    EffectCommand(14, 291, -1, 9, (4 * 256 + 2)),    # Samurai: +2 melee attack
    EffectCommand(14, 560, -1, 9, (4 * 256 + 2)),    # Elite Samurai: +2 melee attack
    EffectCommand(14, 291, -1, 8, (4 * 256 + 1)),    # Samurai: +1 melee armour
    EffectCommand(14, 560, -1, 8, (4 * 256 + 1)),    # Elite Samurai: +1 melee armour
```

An ally gains only if he has such units: these are Samurai, Elite Samurai and more.

---

### 30

> **They ask:** I deleted a technology from `dat.techs` with `del` and now half of the technologies do the wrong thing.
>
> ```python
> del dat.techs[28]
> ```

**Vitruvius:** A technology's number is its place in the list. When you take one out, all behind it move up, and everything that points to them by number now points to a neighbour.

Take a fresh copy of the data file and only hide the one you do not want:

```python
for place in dat.techs[28].research_locations:
    place.location_id = -1
```

New ones always go to the end, with `append`.

---

### 31

> **They ask:** Nobody should be able to research Bloodlines in my mod.

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[435].research_locations:     # Bloodlines
    place.location_id = -1                     # no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 32

> **They ask:** Can you design a new technology for the Teutons? I have no idea yet what it should do.

**Vitruvius:** Gladly. Since the choice is mine, I give them **Rule of the Order**: the slow march, a little less slow. If you had something else in mind, say so, and I change it.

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

---

### 33

> **They ask:** Where do I find out which number a civilization has in the data file?

**Vitruvius:** Do not trust a list, ask the file:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
for number, civ in enumerate(dat.civs):
    print(number, civ.name)
```

If you only want to know whose a technology is, it is even shorter: `dat.techs[28].civ` is the number of the civilization that has Bimaristan, the Saracens.

---

### 34

> **They ask:** I want a new technology for the Byzantines: Cataphracts even better against infantry, and spearmen with 5 more HP.

**Vitruvius:** **Strategikon**, the old book on how to win. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

---

### 35

> **They ask:** The technology shows up for the Franks too, and it was meant for the Saracens.
>
> ```python
> tech.civ = -1
> ```

**Vitruvius:** `-1` means every civilization. Leave the value that the copy brought with it, or take it from a technology that only they have:

```python
tech.civ = dat.techs[28].civ        # Bimaristan belongs to the Saracens
```

---

### 36

> **They ask:** I want +5 infantry attack in an effect command. What number goes into d?

**Vitruvius:** 261.

The class times 256, plus the amount: 1 x 256 + 5 = 261. In Python I would write it so that one can read it later: `(1 * 256 + 5)`.

---

### 37

> **They ask:** I want a new technology for the Saracens, "Caravanserai Oaths": camels with more pierce armour and a bit more speed.

**Vitruvius:** **Caravanserai Oaths**, camels that fear arrows a little less. First the effect, then the technology.

- Camel Rider, Heavy Camel Rider, Imperial Camel Rider: +1 pierce armour, speed +5 percent
- Stable, Castle Age, 300 food and 200 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 28                 # Bimaristan, which only the Saracens have
CASTLE_AGE, STABLE = 102, 101
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Caravanserai Oaths', [
    EffectCommand(4, 329, -1, 8, (3 * 256 + 1)),    # Camel Rider: +1 pierce armour
    EffectCommand(4, 330, -1, 8, (3 * 256 + 1)),    # Heavy Camel Rider: +1 pierce armour
    EffectCommand(4, 207, -1, 8, (3 * 256 + 1)),    # Imperial Camel Rider: +1 pierce armour
    EffectCommand(5, 329, -1, 5, 1.05),             # Camel Rider: speed +5 percent
    EffectCommand(5, 330, -1, 5, 1.05),             # Heavy Camel Rider: speed +5 percent
    EffectCommand(5, 207, -1, 5, 1.05),             # Imperial Camel Rider: speed +5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Caravanserai Oaths'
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
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == STABLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == STABLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=STABLE, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Caravanserai Oaths is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Caravanserai Oaths"
8900 "Research Caravanserai Oaths"
28900 "Research <b>Caravanserai Oaths</b> (<cost>)<br>\nCamel Rider, Heavy Camel Rider, Imperial Camel Rider: +1 pierce armour, speed +5 percent"
17900 "Caravanserai Oaths: Camel Rider, Heavy Camel Rider, Imperial Camel Rider: +1 pierce armour, speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Saracens.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** And if all civilizations should have it?

**Vitruvius:** One line, directly above `dat.techs.append(tech)`:

```python
tech.civ = -1                  # every civilization
```

`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.

---

### 38

> **They ask:** How do I remove Chemistry from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[47].research_locations:     # Chemistry
    place.location_id = -1                     # no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 39

> **They ask:** I want to make a new technology for the Franks civ

**Vitruvius:** Here is a proposal: **Oath of the Peers**, knights who swore not to fall first. Name, price and effect are easy to change afterwards.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Oath of the Peers"
8900 "Research Oath of the Peers"
28900 "Research <b>Oath of the Peers</b> (<cost>)<br>\nKnight, Cavalier, Paladin: +10 hit points"
17900 "Oath of the Peers: Knight, Cavalier, Paladin: +10 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Franks.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 40

> **They ask:** How do I remove Bimaristan from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[28].research_locations:     # Bimaristan
    place.location_id = -1                     # no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 41

> **They ask:** I want a new technology for the Franks: 10 more HP for the knight line.

**Vitruvius:** **Oath of the Peers**, knights who swore not to fall first. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Oath of the Peers"
8900 "Research Oath of the Peers"
28900 "Research <b>Oath of the Peers</b> (<cost>)<br>\nKnight, Cavalier, Paladin: +10 hit points"
17900 "Oath of the Peers: Knight, Cavalier, Paladin: +10 hit points"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Franks.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 42

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(15, 279, -1, 0, 0.9)`

**Vitruvius:** It multiplies the number of hit points of the Scorpion of the whole team by 0.9, so it falls by 10 percent.

---

### 43

> **They ask:** Change the price of Bimaristan to 100 food, 50 gold, research time 25 s. Python.

**Vitruvius:** Bimaristan is technology 28, and its number is its place in the list.

```python
from genieutils.datfile import DatFile
from genieutils.tech import ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD = 0, 3

tech = dat.techs[28]          # Bimaristan
tech.resource_costs = (
    ResearchResourceCost(FOOD, 100, 1),
    ResearchResourceCost(GOLD, 50, 1),
    ResearchResourceCost(-1, -1, 0),
)
for place in tech.research_locations:
    place.research_time = 25

dat.save('changed.dat')
```

A technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 44

> **They ask:** I want a new technology for the Teutons: faster Teutonic Knights.

**Vitruvius:** **Rule of the Order**, the slow march, a little less slow. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

---

### 45

> **They ask:** What does this line in a technology's effect do?
>
> `EffectCommand(2, 40, 1, -1, 0.0)`

**Vitruvius:** It makes the Cataphract available. Type 2 switches a unit on (1) or off (0).

---

### 46

> **They ask:** I want a technology that gives 300 gold once. Possible?

**Vitruvius:** Yes, with the resource command in its effect:

```python
EffectCommand(1, 3, 1, -1, 300.0)      # resource 3 is gold; the 1 after it means "add"
```

Think of the price. A technology for 200 food that gives 300 gold will be bought by everyone in every game, and then it is no longer a decision but a duty.

---

### 47

> **They ask:** I want a new technology for the Franks, "Weighted Axes": Throwing Axemen with +3 attack against buildings.

**Vitruvius:** **Weighted Axes**, axes that bite into gates. First the effect, then the technology.

- Throwing Axeman, Elite Throwing Axeman: +3 attack against buildings
- Castle, Castle Age, 250 food and 250 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 83                 # Bearded Axe, which only the Franks have
CASTLE_AGE, CASTLE = 102, 82
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Weighted Axes', [
    EffectCommand(4, 281, -1, 9, (11 * 256 + 3)),   # Throwing Axeman: +3 attack against buildings
    EffectCommand(4, 531, -1, 9, (11 * 256 + 3)),   # Elite Throwing Axeman: +3 attack against buildings
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Weighted Axes'
tech.effect_id = len(dat.effects) - 1
tech.required_techs = (CASTLE_AGE, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
    ResearchResourceCost(FOOD, 250, 1),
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
print('Weighted Axes is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Weighted Axes"
8900 "Research Weighted Axes"
28900 "Research <b>Weighted Axes</b> (<cost>)<br>\nThrowing Axeman, Elite Throwing Axeman: +3 attack against buildings"
17900 "Weighted Axes: Throwing Axeman, Elite Throwing Axeman: +3 attack against buildings"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Franks.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Could my allies get the bonus too?

**Vitruvius:** Yes. Add 10 to the first number of each `EffectCommand`: 4 becomes 14. These are the same commands "for the team". You research it, and the allies have it as well.

```python
    EffectCommand(14, 281, -1, 9, (11 * 256 + 3)),   # Throwing Axeman: +3 attack against buildings
    EffectCommand(14, 531, -1, 9, (11 * 256 + 3)),   # Elite Throwing Axeman: +3 attack against buildings
```

An ally gains only if he has such units: these are Throwing Axeman, Elite Throwing Axeman.

---

### 48

> **They ask:** Saracens data mod: camels with more pierce armour and a bit more speed, as something you research in the Stable.

**Vitruvius:** **Caravanserai Oaths**, camels that fear arrows a little less. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

- Camel Rider, Heavy Camel Rider, Imperial Camel Rider: +1 pierce armour, speed +5 percent
- Stable, Castle Age, 300 food and 200 gold, 40 seconds

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = 28                 # Bimaristan, which only the Saracens have
CASTLE_AGE, STABLE = 102, 101
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = 7900                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect('Caravanserai Oaths', [
    EffectCommand(4, 329, -1, 8, (3 * 256 + 1)),    # Camel Rider: +1 pierce armour
    EffectCommand(4, 330, -1, 8, (3 * 256 + 1)),    # Heavy Camel Rider: +1 pierce armour
    EffectCommand(4, 207, -1, 8, (3 * 256 + 1)),    # Imperial Camel Rider: +1 pierce armour
    EffectCommand(5, 329, -1, 5, 1.05),             # Camel Rider: speed +5 percent
    EffectCommand(5, 330, -1, 5, 1.05),             # Heavy Camel Rider: speed +5 percent
    EffectCommand(5, 207, -1, 5, 1.05),             # Imperial Camel Rider: speed +5 percent
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = 'Caravanserai Oaths'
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
taken = {p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == STABLE}
taken |= {p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == STABLE}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id=STABLE, research_time=40, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print('Caravanserai Oaths is technology', len(dat.techs) - 1)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "Caravanserai Oaths"
8900 "Research Caravanserai Oaths"
28900 "Research <b>Caravanserai Oaths</b> (<cost>)<br>\nCamel Rider, Heavy Camel Rider, Imperial Camel Rider: +1 pierce armour, speed +5 percent"
17900 "Caravanserai Oaths: Camel Rider, Heavy Camel Rider, Imperial Camel Rider: +1 pierce armour, speed +5 percent"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Saracens.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 49

> **They ask:** I wanted +2 melee attack for the Mameluke but nothing happens when I research it.
>
> ```python
> EffectCommand(4, 282, -1, 9, 2.0)
> ```

**Vitruvius:** For attack and armour the last number must also say **which class**. Your 2 means two points of class 0, but melee is class 4:

```python
EffectCommand(4, 282, -1, 9, 4 * 256 + 2)
```

---

### 50

> **They ask:** I want to make a new technology for the Spanish civ

**Vitruvius:** Here is a proposal: **Tercio**, pike and shot together. Name, price and effect are easy to change afterwards.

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

### 51

> **They ask:** I want a new technology for the Saracens: one more range for trebuchets and mangonels.

**Vitruvius:** **House of Wisdom**, scholars who measure before they throw. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.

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

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
7900 "House of Wisdom"
8900 "Research House of Wisdom"
28900 "Research <b>House of Wisdom</b> (<cost>)<br>\nTrebuchet (Packed), Trebuchet: +1 range; Mangonel, Onager, Siege Onager: +1 range"
17900 "House of Wisdom: Trebuchet (Packed), Trebuchet: +1 range; Mangonel, Onager, Siege Onager: +1 range"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.
2. Work on a **copy** of the data file, and start a game against the computer as the Saracens.
3. Everyone in a multiplayer game needs both mods.

The technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 52

> **They ask:** How do I remove Counterweights from the game with a data mod?

**Vitruvius:** Take it out of its building, but leave the technology itself where it is:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for place in dat.techs[454].research_locations:     # Counterweights
    place.location_id = -1                     # no building offers it any more

dat.save('changed.dat')
```

Never delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 53

> **They ask:** I want to make a new technology for the Byzantines civ

**Vitruvius:** With pleasure. You have not said what it should do, so I propose one, and we can change it: **Strategikon**, the old book on how to win.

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

---

[Next page](tech_v1_03.md)
