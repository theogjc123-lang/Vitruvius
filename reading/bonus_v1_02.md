# Civilization bonuses: data mods, page 2 of 2

### 48

> **They ask:** I want the Koreans to get a new bonus: mangonels cost 10 percent less.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[486].civ          # Eupseong belongs to the Koreans, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Koreans get when the game begins
start.effect_commands += [
    EffectCommand(5, 280, -1, 105, 0.9),            # Mangonel: gold cost -10 percent
    EffectCommand(5, 550, -1, 105, 0.9),            # Onager: gold cost -10 percent
    EffectCommand(5, 588, -1, 105, 0.9),            # Siege Onager: gold cost -10 percent
    EffectCommand(5, 280, -1, 104, 0.9),            # Mangonel: wood cost -10 percent
    EffectCommand(5, 550, -1, 104, 0.9),            # Onager: wood cost -10 percent
    EffectCommand(5, 588, -1, 104, 0.9),            # Siege Onager: wood cost -10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 49

> **They ask:** The Franks should not have Husbandry any more, to balance their new bonus.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Husbandry away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[83].civ           # Bearded Axe belongs to the Franks

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 39.0))      # Husbandry

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Franks have no Husbandry in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 50

> **They ask:** I want the allies of the Saracens to profit too: camels see 2 tiles farther as a team bonus.

**Vitruvius:** Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the Saracens and all their allies.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens

team = dat.effects[dat.civs[owner].team_bonus_id]
team.effect_commands += [
    EffectCommand(4, 329, -1, 1, 2.0),              # Camel Rider: +2 line of sight
    EffectCommand(4, 330, -1, 1, 2.0),              # Heavy Camel Rider: +2 line of sight
    EffectCommand(4, 207, -1, 1, 2.0),              # Imperial Camel Rider: +2 line of sight
]

dat.save('changed.dat')
```

`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.

Here the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 51

> **They ask:** How big should a civ bonus be?

**Vitruvius:** Look at real ones. The Franks have 20 percent more hit points on their riders from the Feudal Age on. Saracen camels have 25 percent more. The Goths pay 15 to 30 percent less for infantry, age by age.

So 5 percent is a courtesy, 10 to 20 percent is a bonus, and above 30 you should ask what you take away in return. A cheap way to balance it is to remove one technology.

---

### 52

> **They ask:** Ballistics should be free and instant for the Byzantines, but not for the others.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[464].civ          # Greek Fire belongs to the Byzantines

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 93, 1, 0, 0.0),      # Ballistics: wood cost is set to 0
    EffectCommand(101, 93, 3, 0, 0.0),      # Ballistics: gold cost is set to 0
    EffectCommand(103, 93, -1, 0, 0.0),     # Ballistics: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 53

> **They ask:** How do I make Forging free for the Romans only? Data mod.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[883].civ          # Ballistas belongs to the Romans

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 67, 0, 0, 0.0),      # Forging: food cost is set to 0
    EffectCommand(103, 67, -1, 0, 0.0),     # Forging: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 54

> **They ask:** How do I give the Romans this bonus in a data mod: the militia line has 5, then 10 more hit points in the Feudal and Castle Age?

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: +5, which makes 10 in all. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[883].civ          # Ballistas belongs to the Romans, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Romans', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Romans', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(101, [                              # Feudal Age
    EffectCommand(4, 74, -1, 0, 5.0),               # Militia: +5 hit points
    EffectCommand(4, 75, -1, 0, 5.0),               # Man-at-Arms: +5 hit points
    EffectCommand(4, 77, -1, 0, 5.0),               # Long Swordsman: +5 hit points
    EffectCommand(4, 473, -1, 0, 5.0),              # Two-Handed Swordsman: +5 hit points
    EffectCommand(4, 567, -1, 0, 5.0),              # Champion: +5 hit points
])

bonus(102, [                              # Castle Age
    EffectCommand(4, 74, -1, 0, 5.0),               # Militia: +5 hit points
    EffectCommand(4, 75, -1, 0, 5.0),               # Man-at-Arms: +5 hit points
    EffectCommand(4, 77, -1, 0, 5.0),               # Long Swordsman: +5 hit points
    EffectCommand(4, 473, -1, 0, 5.0),              # Two-Handed Swordsman: +5 hit points
    EffectCommand(4, 567, -1, 0, 5.0),              # Champion: +5 hit points
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 55

> **They ask:** Where do I find the existing bonuses of the Teutons in the data file?

**Vitruvius:** In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[489].civ          # Ironclad belongs to the Teutons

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

### 56

> **They ask:** New civ bonus for the Turks: Janissaries have 1 more melee armour in the Castle Age and 2 in the Imperial Age. Data mod, please.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: +1, which makes 2 in all. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[491].civ          # Sipahi belongs to the Turks, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Turks', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Turks', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(102, [                              # Castle Age
    EffectCommand(4, 46, -1, 8, (4 * 256 + 1)),     # Janissary: +1 melee armour
    EffectCommand(4, 557, -1, 8, (4 * 256 + 1)),    # Elite Janissary: +1 melee armour
])

bonus(103, [                              # Imperial Age
    EffectCommand(4, 46, -1, 8, (4 * 256 + 1)),     # Janissary: +1 melee armour
    EffectCommand(4, 557, -1, 8, (4 * 256 + 1)),    # Elite Janissary: +1 melee armour
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 57

> **They ask:** Take Forging away from the Romans.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Forging away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[883].civ          # Ballistas belongs to the Romans

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 67.0))      # Forging

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Romans have no Forging in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 58

> **They ask:** I want the Celts to get a new bonus: rams have 10, then 20 percent more hit points in the Castle and Imperial Age.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: 1.0909, because 1.1 x 1.0909 = 1.2. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[482].civ          # Stronghold belongs to the Celts, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Celts', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Celts', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(102, [                              # Castle Age
    EffectCommand(5, 1258, -1, 0, 1.1),             # Battering Ram: hit points +10 percent
    EffectCommand(5, 422, -1, 0, 1.1),              # Capped Ram: hit points +10 percent
    EffectCommand(5, 548, -1, 0, 1.1),              # Siege Ram: hit points +10 percent
])

bonus(103, [                              # Imperial Age
    EffectCommand(5, 1258, -1, 0, 1.0909),          # Battering Ram: hit points +9 percent
    EffectCommand(5, 422, -1, 0, 1.0909),           # Capped Ram: hit points +9 percent
    EffectCommand(5, 548, -1, 0, 1.0909),           # Siege Ram: hit points +9 percent
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 59

> **They ask:** How do I give the Slavs this bonus in a data mod: Boyars cost 10 percent less?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[455].civ          # Detinets belongs to the Slavs, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Slavs get when the game begins
start.effect_commands += [
    EffectCommand(5, 876, -1, 103, 0.9),            # Boyar: food cost -10 percent
    EffectCommand(5, 878, -1, 103, 0.9),            # Elite Boyar: food cost -10 percent
    EffectCommand(5, 876, -1, 105, 0.9),            # Boyar: gold cost -10 percent
    EffectCommand(5, 878, -1, 105, 0.9),            # Elite Boyar: gold cost -10 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 60

> **They ask:** Where do I find the existing bonuses of the Romans in the data file?

**Vitruvius:** In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[883].civ          # Ballistas belongs to the Romans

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

### 61

> **They ask:** The Huns should not have Bloodlines any more, to balance their new bonus.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Bloodlines away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[483].civ          # Marauders belongs to the Huns

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 435.0))      # Bloodlines

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Huns have no Bloodlines in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 62

> **They ask:** Where do I find the existing bonuses of the Saracens in the data file?

**Vitruvius:** In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens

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

### 63

> **They ask:** How do I make Masonry free for the Vikings only? Data mod.

**Vitruvius:** Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[463].civ          # Chieftains belongs to the Vikings

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands += [
    EffectCommand(101, 50, 0, 0, 0.0),      # Masonry: food cost is set to 0
    EffectCommand(101, 50, 1, 0, 0.0),      # Masonry: wood cost is set to 0
    EffectCommand(103, 50, -1, 0, 0.0),     # Masonry: time is set to 0
]

dat.save('changed.dat')
```

101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.

I expect that one must still click on it, only it costs nothing and takes no time. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 64

> **They ask:** New civ bonus for the Malians: Gbetos have 1 more range. Data mod, please.

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[576].civ          # Tigui belongs to the Malians, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Malians get when the game begins
start.effect_commands += [
    EffectCommand(4, 1013, -1, 12, 1.0),            # Gbeto: +1 range
    EffectCommand(4, 1015, -1, 12, 1.0),            # Elite Gbeto: +1 range
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 65

> **They ask:** Take Chemistry away from the Chinese.

**Vitruvius:** The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes Chemistry away:

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[462].civ          # Great Wall belongs to the Chinese

start = dat.effects[dat.civs[owner].tech_tree_id]
start.effect_commands.append(EffectCommand(102, -1, -1, -1, 47.0))      # Chemistry

dat.save('changed.dat')
```

Here the number of the technology stands in the last place, not in the first. If the Chinese have no Chemistry in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 66

> **They ask:** How do I give the Chinese this bonus in a data mod: scorpions cost 15 percent less?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[462].civ          # Great Wall belongs to the Chinese, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Chinese get when the game begins
start.effect_commands += [
    EffectCommand(5, 279, -1, 105, 0.85),           # Scorpion: gold cost -15 percent
    EffectCommand(5, 542, -1, 105, 0.85),           # Heavy Scorpion: gold cost -15 percent
    EffectCommand(5, 279, -1, 104, 0.85),           # Scorpion: wood cost -15 percent
    EffectCommand(5, 542, -1, 104, 0.85),           # Heavy Scorpion: wood cost -15 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 67

> **They ask:** I want the Byzantines to get a new bonus: Cataphracts have 10, then 20 more hit points in the Castle and Imperial Age.

**Vitruvius:** The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.

Mind the second step. The first one remains, so the second only adds the difference: +10, which makes 20 in all. The game itself builds its rising bonuses from separate steps too.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[464].civ          # Greek Fire belongs to the Byzantines, so this is their number

# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, Byzantines', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, Byzantines', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)

bonus(102, [                              # Castle Age
    EffectCommand(4, 40, -1, 0, 10.0),              # Cataphract: +10 hit points
    EffectCommand(4, 553, -1, 0, 10.0),             # Elite Cataphract: +10 hit points
])

bonus(103, [                              # Imperial Age
    EffectCommand(4, 40, -1, 0, 10.0),              # Cataphract: +10 hit points
    EffectCommand(4, 553, -1, 0, 10.0),             # Elite Cataphract: +10 hit points
])

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 68

> **They ask:** How do I give the Goths this bonus in a data mod: Huskarls are 5 percent faster?

**Vitruvius:** The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[16].civ           # Anarchy belongs to the Goths, so this is their number

start = dat.effects[dat.civs[owner].tech_tree_id]      # what the Goths get when the game begins
start.effect_commands += [
    EffectCommand(5, 41, -1, 5, 1.05),              # Huskarl: speed +5 percent
    EffectCommand(5, 555, -1, 5, 1.05),             # Elite Huskarl: speed +5 percent
]

dat.save('changed.dat')
```

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.

The players read the bonuses in the description of the civilization, which is a text of its own (number 120152). Change it in a second mod, in `key-value-modded-strings-utf8.txt`.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

[Back to the list](README.md)
