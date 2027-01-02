# Whole civilizations rebuilt from one wish, page 2 of 2

### 28

> **They ask:** I want a complete data mod for the Saracens: a new unit "Ansar" (a tougher Mameluke, better still against cavalry), a technology "Furusiyya" (something that makes Mamelukes stronger), and the bonus that camels cost 10 percent less. They should lose Siege Engineers for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Ansar**, Castle | a tougher Mameluke, better still against cavalry |
| Technology | **Furusiyya**, Castle, Imperial Age | Mameluke, Elite Mameluke +15 hit points, +2 melee attack; the Ansar gains too |
| Bonus | for the Saracens alone | camels cost 10 percent less |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,377 characters, whole in the lesson itself.]*

**What comes out**

```text
Saracens Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Saracens Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Mameluke, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** We tried it. The Ansar is too good for his price.

**Vitruvius:** Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:

```python
COST = {FOOD: 85, GOLD: 115}
```

That is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.

If he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.

---

### 29

> **They ask:** I want a complete data mod for the Spanish: a new unit "Rodelero" (a swordsman who stands arrows well), a technology "Tercio" (Conquistadors with 2 more melee armour), and the bonus that Conquistadors reload 10 percent faster from the Imperial Age on. They should lose Ring Archer Armor for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Rodelero**, Castle | a swordsman who stands arrows well |
| Technology | **Tercio**, Castle, Imperial Age | Conquistador, Elite Conquistador +2 melee armour |
| Bonus | for the Spanish alone | Conquistadors reload 10 percent faster from the Imperial Age on |
| In return | | no Ring Archer Armor any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,498 characters, whole in the lesson itself.]*

**What comes out**

```text
Spanish Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Spanish Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Man-at-Arms, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 30

> **They ask:** the Goths are boring, can you remake them completely

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Oathsworn**, Castle | a stronger Huskarl, but slower to train |
| Technology | **Spoils of Rome**, Barracks, Imperial Age | Huskarl, Elite Huskarl +4 attack against buildings; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion +2 attack against buildings; the Oathsworn gains too |
| Bonus | for the Goths alone | Huskarls are 5 percent faster |
| In return | | no Ring Archer Armor any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,558 characters, whole in the lesson itself.]*

**What comes out**

```text
Goths Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Goths Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Huskarl, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 31

> **They ask:** Make the Aztecs interesting again. A whole mod please.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Shorn One**, Castle | a Jaguar Warrior with more HP and attack |
| Technology | **Flower War**, Castle, Castle Age | Jaguar Warrior, Elite Jaguar Warrior +3 attack against infantry; the Shorn One gains too |
| Bonus | for the Aztecs alone | Jaguar Warriors have 5 more hit points in the Castle Age and 15 in the Imperial Age |
| In return | | no Arrowslits any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,803 characters, whole in the lesson itself.]*

**What comes out**

```text
Aztecs Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Aztecs Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Jaguar Warrior, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 32

> **They ask:** Make the Huns interesting again. A whole mod please.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Ring Rider**, Stable | a light rider who hurts villagers and archers |
| Technology | **Scourge**, Castle, Imperial Age | Tarkan, Elite Tarkan +5 attack against buildings, speed +5 percent |
| Bonus | for the Huns alone | Cavalry Archers see 2 tiles farther |
| In return | | no Arson any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 5,979 characters, whole in the lesson itself.]*

**What comes out**

```text
Huns Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Huns Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Scout Cavalry, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 33

> **They ask:** the Koreans are boring, can you remake them completely

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **River Lancer**, Archery Range | a cavalry archer with longer range |
| Technology | **Iron Wagons**, Castle, Imperial Age | War Wagon, Elite War Wagon +2 pierce armour |
| Bonus | for the Koreans alone | mangonels cost 10 percent less |
| In return | | no Arrowslits any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,072 characters, whole in the lesson itself.]*

**What comes out**

```text
Koreans Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Koreans Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Cavalry Archer, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 34

> **They ask:** the Slavs are boring, can you remake them completely

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Hearth Companion**, Castle | a Boyar with more pierce armour |
| Technology | **Druzhina Oath**, Castle, Imperial Age | Boyar, Elite Boyar +20 hit points; the Hearth Companion gains too |
| Bonus | for the Slavs alone | Boyars cost 10 percent less |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,013 characters, whole in the lesson itself.]*

**What comes out**

```text
Slavs Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Slavs Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Boyar, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 35

> **They ask:** I want a complete data mod for the Mongols: a new unit "Night Guard" (a Mangudai with more HP but less speed), a technology "The Great Hunt" (Mangudai with +2 against siege units and more sight), and the bonus that scouts cost 10 percent less. They should lose Hoardings for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Night Guard**, Castle | a Mangudai with more HP but less speed |
| Technology | **The Great Hunt**, Castle, Imperial Age | Mangudai, Elite Mangudai +2 line of sight, +2 attack against siege units; the Night Guard gains too |
| Bonus | for the Mongols alone | scouts cost 10 percent less |
| In return | | no Hoardings any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,314 characters, whole in the lesson itself.]*

**What comes out**

```text
Mongols Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Mongols Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Mangudai, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** We tried it. The Night Guard is too good for his price.

**Vitruvius:** Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:

```python
COST = {WOOD: 70, GOLD: 90}
```

That is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.

If he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.

---

### 36

> **They ask:** I want a complete data mod for the Celts: a new unit "Gallowglass" (a slow, strong foot soldier), a technology "Painted Warriors" (Woad Raiders with 10 more HP and a little more speed), and the bonus that rams have 10, then 20 percent more hit points in the Castle and Imperial Age. They should lose Heated Shot for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Gallowglass**, Castle | a slow, strong foot soldier |
| Technology | **Painted Warriors**, Castle, Castle Age | Woad Raider, Elite Woad Raider +10 hit points, speed +5 percent |
| Bonus | for the Celts alone | rams have 10, then 20 percent more hit points in the Castle and Imperial Age |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 7,205 characters, whole in the lesson itself.]*

**What comes out**

```text
Celts Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Celts Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Man-at-Arms, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** How do I give this mod to my friends?

**Vitruvius:** Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.

1. Move both into `mods/local` and play a round yourself.
2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.
3. Choose `Celts Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.
4. Do the same with `Celts Reborn - texts`, and name each in the description of the other.

Your friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.

---

### 37

> **They ask:** I want a complete data mod for the Mayans: a new unit "Holkan" (a fast spearman), a technology "Quetzal Feathers" (Plumed Archers and Eagles that are a bit better), and the bonus that eagles have 1 more pierce armour from the Imperial Age on. They should lose Architecture for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Holkan**, Barracks | a fast spearman |
| Technology | **Quetzal Feathers**, Castle, Castle Age | Plumed Archer, Elite Plumed Archer speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior +5 hit points |
| Bonus | for the Mayans alone | eagles have 1 more pierce armour from the Imperial Age on |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,880 characters, whole in the lesson itself.]*

**What comes out**

```text
Mayans Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Mayans Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Spearman, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** How do I give this mod to my friends?

**Vitruvius:** Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.

1. Move both into `mods/local` and play a round yourself.
2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.
3. Choose `Mayans Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.
4. Do the same with `Mayans Reborn - texts`, and name each in the description of the other.

Your friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.

---

### 38

> **They ask:** I want to rework the Romans. New unit, new tech, new bonus, surprise me

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Praetorian**, Castle | an elite swordsman from the Castle |
| Technology | **Marius' Mules**, Barracks, Castle Age | Centurion, Elite Centurion +15 hit points; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion speed +5 percent; the Praetorian gains too |
| Bonus | for the Romans alone | the militia line has 5, then 10 more hit points in the Feudal and Castle Age |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 8,019 characters, whole in the lesson itself.]*

**What comes out**

```text
Romans Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Romans Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Man-at-Arms, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 39

> **They ask:** I want a complete data mod for the Japanese: a new unit "Ronin" (a Samurai with more attack and less armour), a technology "Folded Steel" (better Samurai, attack and melee armour), and the bonus that the militia line moves 5 percent faster. They should lose Parthian Tactics for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Ronin**, Castle | a Samurai with more attack and less armour |
| Technology | **Folded Steel**, Castle, Imperial Age | Samurai, Elite Samurai +2 melee attack, +1 melee armour; the Ronin gains too |
| Bonus | for the Japanese alone | the militia line moves 5 percent faster |
| In return | | no Parthian Tactics any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,519 characters, whole in the lesson itself.]*

**What comes out**

```text
Japanese Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Japanese Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Samurai, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** Hmm, let them keep Parthian Tactics after all.

**Vitruvius:** As you wish. Take out part 4, this line:

```python
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, 436.0))
```

In part 5 also remove the piece at the end that says `No Parthian Tactics`, or the description will lie.

Then they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.

---

### 40

> **They ask:** I want to rework the Ethiopians. New unit, new tech, new bonus, surprise me

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Lion Blade**, Castle | a Shotel Warrior who lives longer |
| Technology | **Lion of Judah**, Castle, Imperial Age | Shotel Warrior, Elite Shotel Warrior +10 hit points; the Lion Blade gains too |
| Bonus | for the Ethiopians alone | skirmishers cost 15 percent less |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,363 characters, whole in the lesson itself.]*

**What comes out**

```text
Ethiopians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Ethiopians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Shotel Warrior, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 41

> **They ask:** Make the Byzantines interesting again. A whole mod please.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Axe Guard**, Castle | their own Berserk |
| Technology | **Strategikon**, Castle, Imperial Age | Cataphract, Elite Cataphract +6 attack against infantry; Spearman, Pikeman, Halberdier +5 hit points |
| Bonus | for the Byzantines alone | Cataphracts have 10, then 20 more hit points in the Castle and Imperial Age |
| In return | | no Hoardings any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 7,104 characters, whole in the lesson itself.]*

**What comes out**

```text
Byzantines Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Byzantines Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Berserk, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 42

> **They ask:** I want a complete data mod for the Persians: a new unit "Shield Rider" (a heavy rider who is good against infantry), a technology "Royal Stables" (cheaper and faster War Elephants), and the bonus that War Elephants cost 10 percent less. They should lose Ring Archer Armor for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Shield Rider**, Castle | a heavy rider who is good against infantry |
| Technology | **Royal Stables**, Castle, Imperial Age | War Elephant, Elite War Elephant speed +15 percent, -30 food cost |
| Bonus | for the Persians alone | War Elephants cost 10 percent less |
| In return | | no Ring Archer Armor any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,272 characters, whole in the lesson itself.]*

**What comes out**

```text
Persians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Persians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Cataphract, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** How do I give this mod to my friends?

**Vitruvius:** Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.

1. Move both into `mods/local` and play a round yourself.
2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.
3. Choose `Persians Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.
4. Do the same with `Persians Reborn - texts`, and name each in the description of the other.

Your friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.

---

### 43

> **They ask:** Build me a data mod that gives the Mayans a new identity.

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Holkan**, Barracks | a fast spearman |
| Technology | **Quetzal Feathers**, Castle, Castle Age | Plumed Archer, Elite Plumed Archer speed +5 percent; Eagle Scout, Eagle Warrior, Elite Eagle Warrior +5 hit points |
| Bonus | for the Mayans alone | eagles have 1 more pierce armour from the Imperial Age on |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,880 characters, whole in the lesson itself.]*

**What comes out**

```text
Mayans Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Mayans Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Spearman, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 44

> **They ask:** I want a mod called Teutons Reborn. You decide what is in it.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Halfbrother**, Castle | a cheap knight with fewer HP |
| Technology | **Rule of the Order**, Castle, Imperial Age | Teutonic Knight, Elite Teutonic Knight speed +10 percent |
| Bonus | for the Teutons alone | knights have 1 more pierce armour from the Imperial Age on |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,544 characters, whole in the lesson itself.]*

**What comes out**

```text
Teutons Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Teutons Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Knight, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 45

> **They ask:** I want a complete data mod for the Vikings: a new unit "Wolfskin" (a Berserk with much attack and no armour), a technology "Skjaldborg" (infantry that stands arrows better), and the bonus that Berserks do 2 more damage to buildings. They should lose Siege Engineers for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Wolfskin**, Castle | a Berserk with much attack and no armour |
| Technology | **Skjaldborg**, Barracks, Castle Age | Berserk, Elite Berserk +1 pierce armour; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion +1 pierce armour; the Wolfskin gains too |
| Bonus | for the Vikings alone | Berserks do 2 more damage to buildings |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,618 characters, whole in the lesson itself.]*

**What comes out**

```text
Vikings Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Vikings Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Berserk, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 46

> **They ask:** I want a mod called Italians Reborn. You decide what is in it.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Bridge Guard**, Castle | a crossbowman with armour |
| Technology | **Banco di San Giorgio**, Market, Castle Age | Trade Cart (Empty), Trade Cart (Full) speed +10 percent, +50 hit points |
| Bonus | for the Italians alone | Trade Carts are 10 percent faster |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,208 characters, whole in the lesson itself.]*

**What comes out**

```text
Italians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Italians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Crossbowman, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 47

> **They ask:** I want a complete data mod for the Franks: a new unit "Gendarme" (a heavy knight from the Castle), a technology "Oath of the Peers" (10 more HP for the knight line), and the bonus that Throwing Axemen have 5 more hit points from the Imperial Age on. They should lose Siege Engineers for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Gendarme**, Castle | a heavy knight from the Castle |
| Technology | **Oath of the Peers**, Stable, Imperial Age | Knight, Cavalier, Paladin +10 hit points; the Gendarme gains too |
| Bonus | for the Franks alone | Throwing Axemen have 5 more hit points from the Imperial Age on |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,771 characters, whole in the lesson itself.]*

**What comes out**

```text
Franks Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Franks Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Knight, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** Hmm, let them keep Siege Engineers after all.

**Vitruvius:** As you wish. Take out part 4, this line:

```python
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, 377.0))
```

In part 5 also remove the piece at the end that says `No Siege Engineers`, or the description will lie.

Then they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.

---

### 48

> **They ask:** I want a complete data mod for the Romans: a new unit "Praetorian" (an elite swordsman from the Castle), a technology "Marius' Mules" (faster infantry and tougher Centurions), and the bonus that the militia line has 5, then 10 more hit points in the Feudal and Castle Age. They should lose Architecture for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Praetorian**, Castle | an elite swordsman from the Castle |
| Technology | **Marius' Mules**, Barracks, Castle Age | Centurion, Elite Centurion +15 hit points; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion speed +5 percent; the Praetorian gains too |
| Bonus | for the Romans alone | the militia line has 5, then 10 more hit points in the Feudal and Castle Age |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 8,019 characters, whole in the lesson itself.]*

**What comes out**

```text
Romans Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Romans Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Man-at-Arms, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** How do I give this mod to my friends?

**Vitruvius:** Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.

1. Move both into `mods/local` and play a round yourself.
2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.
3. Choose `Romans Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.
4. Do the same with `Romans Reborn - texts`, and name each in the description of the other.

Your friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.

---

[Back to the list](README.md)
