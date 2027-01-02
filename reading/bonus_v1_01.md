# Civilization bonuses: data mods, page 1 of 2

### 1

> **They ask:** I set the tech cost with type 101 in a bonus for the Imperial Age, and nothing happens.

**Vitruvius:** The notes of Advanced Genie Editor say that the types 101, 102 and 103 only work at the start of a game. They belong into the effect of the technology tree, `dat.civs[owner].tech_tree_id`, or into the team bonus.

For a later age choose something else, for example a cheaper unit or a faster building.

---

### 2

> **They ask:** How do I make Loom free for the Saracens only? Data mod.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 22, 3, 0, 0.0),      # Loom: gold cost is set to 0
    EffectCommand(103, 22, -1, 0, 0.0),     # Loom: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 3

> **They ask:** How do I give the Teutons this bonus in a data mod: knights have 1 more pierce armour from the Imperial Age on?

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[489].civ          # Ironclad belongs to the Teutons, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Teutons', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Teutons', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(103, [                              # Imperial Age
    EffectCommand(4, 38, -1, 8, (3 * 256 + 1)),     # Knight: +1 pierce armour
    EffectCommand(4, 283, -1, 8, (3 * 256 + 1)),    # Cavalier: +1 pierce armour
    EffectCommand(4, 569, -1, 8, (3 * 256 + 1)),    # Paladin: +1 pierce armour
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 4

> **They ask:** I want the Romans to get a new bonus: scorpions move 10 percent faster.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[883].civ          # Ballistas belongs to the Romans, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Romans get when the game begins
start.effect_commands += [
    EffectCommand(5, 279, -1, 5, 1.1),              # Scorpion: speed +10 percent
    EffectCommand(5, 542, -1, 5, 1.1),              # Heavy Scorpion: speed +10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 5

> **They ask:** My bonus for the Castle Age never comes.
>
> ```python
> tech.required_techs = (102, -1, -1, -1, -1, -1)
> tech.required_tech_count = 2
> ```

**Vitruvius:** It waits for two finished technologies, and only one is named. The pattern probably needed two. Set the count as well:

```python
tech.required_techs = (102, -1, -1, -1, -1, -1)      # Castle Age
tech.required_tech_count = 1
```

---

### 6

> **They ask:** I changed the HP of the unit in `dat.civs[x].units` directly instead of writing a bonus. Is that wrong?

**Vitruvius:** No, for a bonus from the first minute it is even the simplest way. Each civilization has its own copy of every unit, so this changes the knights of one alone:

```python
knight = dat.civs[owner].units[38]
knight.hit_points += 10
```

Two differences. It cannot wait for an age. And who reads the bonuses later will not find it among them, so write it down somewhere.

Remember the Cavalier (283) and the Paladin (569). They are units of their own.

---

### 7

> **They ask:** I want the Mongols to get a new bonus: scouts cost 10 percent less.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[487].civ          # Nomads belongs to the Mongols, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Mongols get when the game begins
start.effect_commands += [
    EffectCommand(5, 448, -1, 103, 0.9),            # Scout Cavalry: food cost -10 percent
    EffectCommand(5, 546, -1, 103, 0.9),            # Light Cavalry: food cost -10 percent
    EffectCommand(5, 441, -1, 103, 0.9),            # Hussar: food cost -10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 8

> **They ask:** How do I give the Italians this bonus in a data mod: Trade Carts are 10 percent faster?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[499].civ          # Silk Road belongs to the Italians, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Italians get when the game begins
start.effect_commands += [
    EffectCommand(5, 128, -1, 5, 1.1),              # Trade Cart (Empty): speed +10 percent
    EffectCommand(5, 204, -1, 5, 1.1),              # Trade Cart (Full): speed +10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 9

> **They ask:** New civ bonus for the Britons: archers see one tile farther in the Feudal Age and two in the Castle Age. Data mod, please.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: +1, which makes 2 in all. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[3].civ            # Yeomen belongs to the Britons, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Britons', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Britons', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(101, [                              # Feudal Age
    EffectCommand(4, 4, -1, 1, 1.0),                # Archer: +1 line of sight
    EffectCommand(4, 24, -1, 1, 1.0),               # Crossbowman: +1 line of sight
    EffectCommand(4, 492, -1, 1, 1.0),              # Arbalester: +1 line of sight
])

bonus(102, [                              # Castle Age
    EffectCommand(4, 4, -1, 1, 1.0),                # Archer: +1 line of sight
    EffectCommand(4, 24, -1, 1, 1.0),               # Crossbowman: +1 line of sight
    EffectCommand(4, 492, -1, 1, 1.0),              # Arbalester: +1 line of sight
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 10

> **They ask:** How do I make Husbandry free for the Franks only? Data mod.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[83].civ           # Bearded Axe belongs to the Franks

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 39, 0, 0, 0.0),      # Husbandry: food cost is set to 0
    EffectCommand(103, 39, -1, 0, 0.0),     # Husbandry: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 11

> **They ask:** The Saracens should not have Loom any more, to balance their new bonus.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Loom away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 22.0))      # Loom

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Saracens have no Loom in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 12

> **They ask:** I copied a C-Bonus and changed its effect, but another civilization gets my bonus and the Saracens get nothing.
>
> ```python
> tech = copy.deepcopy(pattern)
> tech.effect_id = len(dat.effects) - 1
> ```

**Vitruvius:** The copy still belongs to the civilization whose bonus you took as a pattern. Give it its new owner:

```python
tech = copy.deepcopy(pattern)
tech.civ = dat.techs[28].civ            # Bimaristan belongs to the Saracens
tech.effect_id = len(dat.effects) - 1
```

---

### 13

> **They ask:** New civ bonus for the Spanish: Conquistadors reload 10 percent faster from the Imperial Age on. Data mod, please.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[492].civ          # Inquisition belongs to the Spanish, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Spanish', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Spanish', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(103, [                              # Imperial Age
    EffectCommand(5, 771, -1, 10, 0.9),             # Conquistador: time between two attacks -10 percent
    EffectCommand(5, 773, -1, 10, 0.9),             # Elite Conquistador: time between two attacks -10 percent
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 14

> **They ask:** I want the Japanese to get a new bonus: the militia line moves 5 percent faster.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[484].civ          # Yasama belongs to the Japanese, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Japanese get when the game begins
start.effect_commands += [
    EffectCommand(5, 74, -1, 5, 1.05),              # Militia: speed +5 percent
    EffectCommand(5, 75, -1, 5, 1.05),              # Man-at-Arms: speed +5 percent
    EffectCommand(5, 77, -1, 5, 1.05),              # Long Swordsman: speed +5 percent
    EffectCommand(5, 473, -1, 5, 1.05),             # Two-Handed Swordsman: speed +5 percent
    EffectCommand(5, 567, -1, 5, 1.05),             # Champion: speed +5 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 15

> **They ask:** New civ bonus for the Persians: War Elephants cost 10 percent less. Data mod, please.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[488].civ          # Kamandaran belongs to the Persians, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Persians get when the game begins
start.effect_commands += [
    EffectCommand(5, 239, -1, 103, 0.9),            # War Elephant: food cost -10 percent
    EffectCommand(5, 558, -1, 103, 0.9),            # Elite War Elephant: food cost -10 percent
    EffectCommand(5, 239, -1, 105, 0.9),            # War Elephant: gold cost -10 percent
    EffectCommand(5, 558, -1, 105, 0.9),            # Elite War Elephant: gold cost -10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 16

> **They ask:** I want to give a civ a new bonus

**Vitruvius:** Gladly. Three questions: **which civilization**, **what should be better**, and **from which age on**?

If you leave the second to me, I will look for something that fits them and that they do not have yet.

---

### 17

> **They ask:** Where do I find the existing bonuses of the Mayans in the data file?

**Vitruvius:** In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[485].civ          # Hul'che Javelineers belongs to the Mayans

def show(effect):
    for c in effect.effect_commands:
        print('     ', c.type, c.a, c.b, c.c, c.d)

for number, tech in enumerate(dat.techs):
    hidden = all(p.location_id <= 0 for p in tech.research_locations)
    if tech.civ == owner and hidden and tech.effect_id >= 0:
        print(number, tech.name, '| needs', [t for t in tech.required_techs if t >= 0])
        show(dat.effects[tech.effect_id])

print('at the start:')
show(dat.effects[dat.civs[owner].tech_tree_id])
print('for the team:')
show(dat.effects[dat.civs[owner].team_bonus_id])
```

The five numbers of a command are: what is done, to which unit, to which class, which property, how much. So `4 125 -1 0 5.0` means: add, Monk, no class, hit points, 5. In the effect for the beginning expect a long list of 102, the technologies they lack.

To **change** a bonus, take its number from this list and change the last figure of the command. To **remove** it, set `dat.techs[number].effect_id = -1`. Never delete it from the list. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 18

> **They ask:** How do I give the Vikings this bonus in a data mod: Berserks do 2 more damage to buildings?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[463].civ          # Chieftains belongs to the Vikings, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Vikings get when the game begins
start.effect_commands += [
    EffectCommand(4, 692, -1, 9, (11 * 256 + 2)),   # Berserk: +2 attack against buildings
    EffectCommand(4, 694, -1, 9, (11 * 256 + 2)),   # Elite Berserk: +2 attack against buildings
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 19

> **They ask:** How do civilization bonuses work in the data file?

**Vitruvius:** There are three drawers:

1. **For the beginning:** the effect whose number stands in `civ.tech_tree_id`. It is applied when the game begins. Here stands also what the civilization lacks.
2. **For an age:** unseen technologies. They belong to one civilization, no building offers them, and they come by themselves when their age is reached. The game's own are called "C-Bonus", and there are about 350.
3. **For the team:** the effect whose number stands in `civ.team_bonus_id`.

All three are made of the same commands as any technology. Who can write a technology can write a bonus.

---

### 20

> **They ask:** The Vikings should not have Masonry any more, to balance their new bonus.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Masonry away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[463].civ          # Chieftains belongs to the Vikings

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 50.0))      # Masonry

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Vikings have no Masonry in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 21

> **They ask:** New civ bonus for the Ethiopians: skirmishers cost 15 percent less. Data mod, please.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[574].civ          # Royal Heirs belongs to the Ethiopians, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Ethiopians get when the game begins
start.effect_commands += [
    EffectCommand(5, 7, -1, 103, 0.85),             # Skirmisher: food cost -15 percent
    EffectCommand(5, 6, -1, 103, 0.85),             # Elite Skirmisher: food cost -15 percent
    EffectCommand(5, 1155, -1, 103, 0.85),          # Imperial Skirmisher: food cost -15 percent
    EffectCommand(5, 7, -1, 104, 0.85),             # Skirmisher: wood cost -15 percent
    EffectCommand(5, 6, -1, 104, 0.85),             # Elite Skirmisher: wood cost -15 percent
    EffectCommand(5, 1155, -1, 104, 0.85),          # Imperial Skirmisher: wood cost -15 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 22

> **They ask:** Add this to the team bonus of the Celts: rams are 10 percent faster.

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Celts and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[482].civ          # Stronghold belongs to the Celts

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(5, 1258, -1, 5, 1.1),             # Battering Ram: speed +10 percent
    EffectCommand(5, 422, -1, 5, 1.1),              # Capped Ram: speed +10 percent
    EffectCommand(5, 548, -1, 5, 1.1),              # Siege Ram: speed +10 percent
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 23

> **They ask:** Where do I find the existing bonuses of the Franks in the data file?

**Vitruvius:** In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[83].civ           # Bearded Axe belongs to the Franks

def show(effect):
    for c in effect.effect_commands:
        print('     ', c.type, c.a, c.b, c.c, c.d)

for number, tech in enumerate(dat.techs):
    hidden = all(p.location_id <= 0 for p in tech.research_locations)
    if tech.civ == owner and hidden and tech.effect_id >= 0:
        print(number, tech.name, '| needs', [t for t in tech.required_techs if t >= 0])
        show(dat.effects[tech.effect_id])

print('at the start:')
show(dat.effects[dat.civs[owner].tech_tree_id])
print('for the team:')
show(dat.effects[dat.civs[owner].team_bonus_id])
```

The five numbers of a command are: what is done, to which unit, to which class, which property, how much. So `4 125 -1 0 5.0` means: add, Monk, no class, hit points, 5. In the effect for the beginning expect a long list of 102, the technologies they lack.

To **change** a bonus, take its number from this list and change the last figure of the command. To **remove** it, set `dat.techs[number].effect_id = -1`. Never delete it from the list. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 24

> **They ask:** My Mamelukes should cost 10 percent less in the Castle Age and 20 percent less in the Imperial Age. In the Imperial Age it is 28 percent!
>
> ```python
> bonus(102, [EffectCommand(5, 282, -1, 103, 0.9)])
> bonus(103, [EffectCommand(5, 282, -1, 103, 0.8)])
> ```

**Vitruvius:** The first step remains when the second comes, and 0.9 x 0.8 = 0.72. The second must only add what is missing: 0.8 / 0.9 = 0.8889.

```python
bonus(102, [EffectCommand(5, 282, -1, 103, 0.9)])
bonus(103, [EffectCommand(5, 282, -1, 103, 0.8889)])
```

The same for gold (105), and for the Elite Mameluke, 556.

---

### 25

> **They ask:** New civ bonus for the Franks: Throwing Axemen have 5 more hit points from the Imperial Age on. Data mod, please.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[83].civ           # Bearded Axe belongs to the Franks, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Franks', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Franks', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(103, [                              # Imperial Age
    EffectCommand(4, 281, -1, 0, 5.0),              # Throwing Axeman: +5 hit points
    EffectCommand(4, 531, -1, 0, 5.0),              # Elite Throwing Axeman: +5 hit points
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The players read the bonuses in the description of the civilization, which is a text of its own (number 120151). Change it in a second mod, in `key-value-modded-strings-utf8.txt`.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 26

> **They ask:** Add this to the team bonus of the Slavs: monks have 5 more hit points.

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Slavs and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[455].civ          # Detinets belongs to the Slavs

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(4, 125, -1, 0, 5.0),              # Monk: +5 hit points
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 27

> **They ask:** Bloodlines should be free and instant for the Huns, but not for the others.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[483].civ          # Marauders belongs to the Huns

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 435, 0, 0, 0.0),     # Bloodlines: food cost is set to 0
    EffectCommand(101, 435, 3, 0, 0.0),     # Bloodlines: gold cost is set to 0
    EffectCommand(103, 435, -1, 0, 0.0),    # Bloodlines: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 28

> **They ask:** How do I give the Britons this bonus in a data mod: archers cost 10 percent less?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[3].civ            # Yeomen belongs to the Britons, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Britons get when the game begins
start.effect_commands += [
    EffectCommand(5, 4, -1, 105, 0.9),              # Archer: gold cost -10 percent
    EffectCommand(5, 24, -1, 105, 0.9),             # Crossbowman: gold cost -10 percent
    EffectCommand(5, 492, -1, 105, 0.9),            # Arbalester: gold cost -10 percent
    EffectCommand(5, 4, -1, 104, 0.9),              # Archer: wood cost -10 percent
    EffectCommand(5, 24, -1, 104, 0.9),             # Crossbowman: wood cost -10 percent
    EffectCommand(5, 492, -1, 104, 0.9),            # Arbalester: wood cost -10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 29

> **They ask:** I want the Saracens to get a new bonus: camels cost 10 percent less.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Saracens get when the game begins
start.effect_commands += [
    EffectCommand(5, 329, -1, 103, 0.9),            # Camel Rider: food cost -10 percent
    EffectCommand(5, 330, -1, 103, 0.9),            # Heavy Camel Rider: food cost -10 percent
    EffectCommand(5, 207, -1, 103, 0.9),            # Imperial Camel Rider: food cost -10 percent
    EffectCommand(5, 329, -1, 105, 0.9),            # Camel Rider: gold cost -10 percent
    EffectCommand(5, 330, -1, 105, 0.9),            # Heavy Camel Rider: gold cost -10 percent
    EffectCommand(5, 207, -1, 105, 0.9),            # Imperial Camel Rider: gold cost -10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The players read the bonuses in the description of the civilization, which is a text of its own (number 120158). Change it in a second mod, in `key-value-modded-strings-utf8.txt`.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 30

> **They ask:** data mod: Mongols team bonus, Cavalry Archers see 2 tiles farther

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Mongols and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[487].civ          # Nomads belongs to the Mongols

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(4, 39, -1, 1, 2.0),               # Cavalry Archer: +2 line of sight
    EffectCommand(4, 474, -1, 1, 2.0),              # Heavy Cavalry Archer: +2 line of sight
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 31

> **They ask:** Where do the bonuses in the civ description come from? They did not change with my mod.

**Vitruvius:** They are only a text, and the game does not compare it with the data. You write it yourself, in `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`. For the Saracens it is number 120158, for the Franks 120151, for the Goths 120152.

Copy the old text from `key-value-strings-utf8.txt`, change the line in question and leave the signs such as `<br>` as they are. Put it into a mod of its own, not into the data mod.

---

### 32

> **They ask:** Can I give a civ a bonus without a data mod?

**Vitruvius:** Yes, for a map or a scenario, and that is often the better way, for nobody has to install anything.

In XS you ask each player for his civilization and change only his units:

```xs
void main() {
  for (p = 1; <= xsGetNumPlayers()) {
    if (xsGetPlayerCivilization(p) == cSaracens) {
      xsEffectAmount(cMulAttribute, 329, cHitpoints, 1.1, p);      // Camel Rider
    }
  }
}
```

But it holds only on this map. For all maps and games you need the data mod.

---

### 33

> **They ask:** The Japanese should not have Wheelbarrow any more, to balance their new bonus.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Wheelbarrow away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[484].civ          # Yasama belongs to the Japanese

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 213.0))      # Wheelbarrow

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Japanese have no Wheelbarrow in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 34

> **They ask:** Wheelbarrow should be free and instant for the Japanese, but not for the others.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[484].civ          # Yasama belongs to the Japanese

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 213, 0, 0, 0.0),     # Wheelbarrow: food cost is set to 0
    EffectCommand(101, 213, 1, 0, 0.0),     # Wheelbarrow: wood cost is set to 0
    EffectCommand(103, 213, -1, 0, 0.0),    # Wheelbarrow: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 35

> **They ask:** I want the Mayans to get a new bonus: eagles have 1 more pierce armour from the Imperial Age on.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[485].civ          # Hul'che Javelineers belongs to the Mayans, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Mayans', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Mayans', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(103, [                              # Imperial Age
    EffectCommand(4, 751, -1, 8, (3 * 256 + 1)),    # Eagle Scout: +1 pierce armour
    EffectCommand(4, 753, -1, 8, (3 * 256 + 1)),    # Eagle Warrior: +1 pierce armour
    EffectCommand(4, 752, -1, 8, (3 * 256 + 1)),    # Elite Eagle Warrior: +1 pierce armour
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 36

> **They ask:** How do I give the Magyars this bonus in a data mod: scouts do 1 more melee damage in the Feudal Age and 2 in the Castle Age?

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: +1, which makes 2 in all. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[514].civ          # Corvinian Army belongs to the Magyars, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Magyars', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Magyars', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(101, [                              # Feudal Age
    EffectCommand(4, 448, -1, 9, (4 * 256 + 1)),    # Scout Cavalry: +1 melee attack
    EffectCommand(4, 546, -1, 9, (4 * 256 + 1)),    # Light Cavalry: +1 melee attack
    EffectCommand(4, 441, -1, 9, (4 * 256 + 1)),    # Hussar: +1 melee attack
])

bonus(102, [                              # Castle Age
    EffectCommand(4, 448, -1, 9, (4 * 256 + 1)),    # Scout Cavalry: +1 melee attack
    EffectCommand(4, 546, -1, 9, (4 * 256 + 1)),    # Light Cavalry: +1 melee attack
    EffectCommand(4, 441, -1, 9, (4 * 256 + 1)),    # Hussar: +1 melee attack
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 37

> **They ask:** data mod: Goths team bonus, the militia line moves 5 percent faster

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Goths and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[16].civ           # Anarchy belongs to the Goths

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(5, 74, -1, 5, 1.05),              # Militia: speed +5 percent
    EffectCommand(5, 75, -1, 5, 1.05),              # Man-at-Arms: speed +5 percent
    EffectCommand(5, 77, -1, 5, 1.05),              # Long Swordsman: speed +5 percent
    EffectCommand(5, 473, -1, 5, 1.05),             # Two-Handed Swordsman: speed +5 percent
    EffectCommand(5, 567, -1, 5, 1.05),             # Champion: speed +5 percent
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 38

> **They ask:** Take Ballistics away from the Byzantines.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Ballistics away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[464].civ          # Greek Fire belongs to the Byzantines

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 93.0))      # Ballistics

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Byzantines have no Ballistics in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 39

> **They ask:** How do I give the Saracens this bonus in a data mod: Mamelukes cost 10 percent less in the Castle Age and 20 percent less in the Imperial Age?

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: 0.8889, because 0.9 x 0.8889 = 0.8. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Saracens', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Saracens', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(102, [                              # Castle Age
    EffectCommand(5, 282, -1, 103, 0.9),            # Mameluke: food cost -10 percent
    EffectCommand(5, 556, -1, 103, 0.9),            # Elite Mameluke: food cost -10 percent
    EffectCommand(5, 282, -1, 105, 0.9),            # Mameluke: gold cost -10 percent
    EffectCommand(5, 556, -1, 105, 0.9),            # Elite Mameluke: gold cost -10 percent
])

bonus(103, [                              # Imperial Age
    EffectCommand(5, 282, -1, 103, 0.8889),         # Mameluke: food cost -11 percent
    EffectCommand(5, 556, -1, 103, 0.8889),         # Elite Mameluke: food cost -11 percent
    EffectCommand(5, 282, -1, 105, 0.8889),         # Mameluke: gold cost -11 percent
    EffectCommand(5, 556, -1, 105, 0.8889),         # Elite Mameluke: gold cost -11 percent
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The players read the bonuses in the description of the civilization, which is a text of its own (number 120158). Change it in a second mod, in `key-value-modded-strings-utf8.txt`.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 40

> **They ask:** Where do I find the existing bonuses of the Goths in the data file?

**Vitruvius:** In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[16].civ           # Anarchy belongs to the Goths

def show(effect):
    for c in effect.effect_commands:
        print('     ', c.type, c.a, c.b, c.c, c.d)

for number, tech in enumerate(dat.techs):
    hidden = all(p.location_id <= 0 for p in tech.research_locations)
    if tech.civ == owner and hidden and tech.effect_id >= 0:
        print(number, tech.name, '| needs', [t for t in tech.required_techs if t >= 0])
        show(dat.effects[tech.effect_id])

print('at the start:')
show(dat.effects[dat.civs[owner].tech_tree_id])
print('for the team:')
show(dat.effects[dat.civs[owner].team_bonus_id])
```

The five numbers of a command are: what is done, to which unit, to which class, which property, how much. So `4 125 -1 0 5.0` means: add, Monk, no class, hit points, 5. In the effect for the beginning expect a long list of 102, the technologies they lack.

To **change** a bonus, take its number from this list and change the last figure of the command. To **remove** it, set `dat.techs[number].effect_id = -1`. Never delete it from the list. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 41

> **They ask:** How do I give the Huns this bonus in a data mod: Cavalry Archers see 2 tiles farther?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[483].civ          # Marauders belongs to the Huns, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Huns get when the game begins
start.effect_commands += [
    EffectCommand(4, 39, -1, 1, 2.0),               # Cavalry Archer: +2 line of sight
    EffectCommand(4, 474, -1, 1, 2.0),              # Heavy Cavalry Archer: +2 line of sight
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 42

> **They ask:** How do I make Chemistry free for the Chinese only? Data mod.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[462].civ          # Great Wall belongs to the Chinese

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 47, 0, 0, 0.0),      # Chemistry: food cost is set to 0
    EffectCommand(101, 47, 3, 0, 0.0),      # Chemistry: gold cost is set to 0
    EffectCommand(103, 47, -1, 0, 0.0),     # Chemistry: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 43

> **They ask:** Add this to the team bonus of the Franks: the spearman line has 5 more hit points.

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Franks and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[83].civ           # Bearded Axe belongs to the Franks

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(4, 93, -1, 0, 5.0),               # Spearman: +5 hit points
    EffectCommand(4, 358, -1, 0, 5.0),              # Pikeman: +5 hit points
    EffectCommand(4, 359, -1, 0, 5.0),              # Halberdier: +5 hit points
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 44

> **They ask:** I want the allies of the Turks to profit too: Bombard Cannons cost 5 percent less as a team bonus.

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Turks and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[491].civ          # Sipahi belongs to the Turks

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(5, 36, -1, 105, 0.95),            # Bombard Cannon: gold cost -5 percent
    EffectCommand(5, 36, -1, 104, 0.95),            # Bombard Cannon: wood cost -5 percent
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 45

> **They ask:** How do I give the Aztecs this bonus in a data mod: Jaguar Warriors have 5 more hit points in the Castle Age and 15 in the Imperial Age?

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: +10, which makes 15 in all. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[460].civ          # Atlatl belongs to the Aztecs, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Aztecs', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Aztecs', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(102, [                              # Castle Age
    EffectCommand(4, 725, -1, 0, 5.0),              # Jaguar Warrior: +5 hit points
    EffectCommand(4, 726, -1, 0, 5.0),              # Elite Jaguar Warrior: +5 hit points
])

bonus(103, [                              # Imperial Age
    EffectCommand(4, 725, -1, 0, 10.0),             # Jaguar Warrior: +10 hit points
    EffectCommand(4, 726, -1, 0, 10.0),             # Elite Jaguar Warrior: +10 hit points
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 46

> **They ask:** Add this to the team bonus of the Britons: skirmishers have 5 more hit points.

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Britons and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[3].civ            # Yeomen belongs to the Britons

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(4, 7, -1, 0, 5.0),                # Skirmisher: +5 hit points
    EffectCommand(4, 6, -1, 0, 5.0),                # Elite Skirmisher: +5 hit points
    EffectCommand(4, 1155, -1, 0, 5.0),             # Imperial Skirmisher: +5 hit points
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 47

> **They ask:** Can I add a completely new civilization?

**Vitruvius:** I cannot show you a way that I could vouch for. In the data file a civilization is an entry in `dat.civs` with its own copy of every unit. But the game also has to offer it in the menu, give it a name, an emblem, a technology tree and a language, and those live in other files. I have no reliable source for that.

What works with the means I know: **rebuild an existing one**. Take a civilization you never play, give it new bonuses, a new unique unit, new technologies, and change its texts. To the player it is a new people.

---

[Next page](bonus_v1_02.md)
