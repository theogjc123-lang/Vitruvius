# The language XS: its functions, its laws, and the false friends from C, page 7 of 7

### 834

> **They ask:** How do I write a player's name into a message?

**Vitruvius:** With `xsGetPlayerName`. It gives the name as text.

```xs
void main() {
    xsChatData("Ave, " + xsGetPlayerName(1) + "!");
}
```

---

### 835

> **They ask:** Does XS have goto?

**Vitruvius:** The word exists, but nobody knows how to write a label for it, and using it crashes the game. Use functions, `if` and loops.

---

### 836

> **They ask:** What does `xsGetVictoryPlayerForSecondaryGameMode` take and give back?

**Vitruvius:** `int xsGetVictoryPlayerForSecondaryGameMode()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int holder = xsGetVictoryPlayerForSecondaryGameMode();
}
```

---

### 837

> **They ask:** make AIs team up with each other at 10:00

**Vitruvius:** It looks who is a computer and who a human, makes the computers friends and the humans their enemies. The last argument makes the other side answer in kind.

```xs
rule league
    active
    minInterval 5
{
    if (xsGetGameTime() < 600) {
        return;
    }
    for (a = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerType(a) != cPlayerTypeComputer) {
            continue;
        }
        for (b = 1; <= xsGetNumPlayers()) {
            if (a == b) {
                continue;
            }
            if (xsGetPlayerType(b) == cPlayerTypeComputer) {
                xsSetDiplomacy(a, b, cDiplomacyAlly, true);
            } else {
                xsSetDiplomacy(a, b, cDiplomacyEnemy, true);
            }
        }
    }
    xsChatData("The machines have made a league.");
    xsDisableSelf();
}
```

---

### 838

> **They ask:** xsSetUnitOwner arguments?

**Vitruvius:** `bool xsSetUnitOwner(int unitId, int playerId, bool flashObject)`. It gives back a `bool`. `flashObject` may be left out. For example:

```xs
void main() {
    xsSetUnitOwner(101, 2);
}
```

---

### 839

> **They ask:** What happens when infiniteRecursionLimit is reached?

**Vitruvius:** The whole script ends in silence, and already at the call before: with a limit of 10 only nine work. Do not use it as a brake; count for yourself and return in time.

---

### 840

> **They ask:** I need the time more precisely than in seconds.

**Vitruvius:** With `xsGetWorldTime`. It gives the game time in thousandths of a second.

```xs
void main() {
    int now = xsGetWorldTime();
}
```

---

### 841

> **They ask:** Which number do I give xsEffectAmount to set bonus attack against cavalry to 25?

**Vitruvius:** 2073: the class times 256 plus the value, 8 × 256 + 25. In the script it reads better as `cDamageClassCavalry * 256 + 25`, with the attribute `cAttack`.

---

### 842

> **They ask:** How do I read a sound event of an object back as a number?

**Vitruvius:** With `bitCastToInt`. `xsGetObjectAttribute` gives a float. For such attributes this turns the same bits into the whole number again.

```xs
void main() {
    float packed = bitCastToFloat(8000);
    int sound = bitCastToInt(packed);
}
```

---

### 843

> **They ask:** What does runImmediately do in a rule?

**Vitruvius:** Nobody has found out; the XS guide itself says so. Leave it away.

---

### 844

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> int found = -1;
>
> int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
>     int count = 0;
>     xsGetPlayerUnitIds(player, family, found);
>     for (int i = 0; i < xsArrayGetSize(found); i++) {
>         vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
>         if (dist(here, spot) <= reach) {
>             count = count + 1;
>         }
>     }
>     return (count);
> }
>
> rule holdTheHill
>     active
>     minInterval 5
> {
>     if (found == -1) {
>         found = xsArrayCreateInt(1, -1);
>     }
>     float middle = 0.5 * xsGetMapWidth();
>     vector hill = xsVectorSet(middle, middle, 0.0);
>     int best = 0;
>     int most = 0;
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
>         if (men > most) {
>             most = men;
>             best = p;
>         } else if (men == most) {
>             best = 0;
>         }
>     }
>     if (best > 0) {
>         float gold = xsPlayerAttribute(best, cAttributeGold);
>         gold = gold + 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
int found = -1;

int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
    int count = 0;
    xsGetPlayerUnitIds(player, family, found);
    for (i = 0; < xsArrayGetSize(found)) {
        vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
        if (dist(here, spot) <= reach) {
            count = count + 1;
        }
    }
    return (count);
}

rule holdTheHill
    active
    minInterval 5
{
    if (found == -1) {
        found = xsArrayCreateInt(1, -1);
    }
    float middle = 0.5 * xsGetMapWidth();
    vector hill = xsVectorSet(middle, middle, 0.0);
    int best = 0;
    int most = 0;
    for (p = 1; <= xsGetNumPlayers()) {
        int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
        if (men > most) {
            most = men;
            best = p;
        } else if (men == most) {
            best = 0;
        }
    }
    if (best > 0) {
        float gold = xsPlayerAttribute(best, cAttributeGold);
        gold = gold + 10.0;
        xsSetPlayerAttribute(best, cAttributeGold, gold);
    }
}
```

---

### 845

> **They ask:** How do I remove the first task of a unit type?

**Vitruvius:** With `xsModifyObjectTasks`. The number of the task decides. 0 and above puts the task in hand at that place, or changes what is there if the last argument is true. To remove task N write -(N+1), so -1 removes the first.

```xs
void main() {
    xsModifyObjectTasks(125, 1, -1);
}
```

---

### 846

> **They ask:** How do I fill a unit's charge at once?

**Vitruvius:** With `xsSetUnitCharge`. It sets the charge of that unit.

```xs
void main() {
    xsSetUnitCharge(101, 25.0);
}
```

---

### 847

> **They ask:** How do I give a player a technology for free?

**Vitruvius:** With `xsResearchTechnology`. It takes the technology, whether to force it, whether it must be available, and the player. For one that the player could not research himself, force it and set the third to false. Never call it twice for the same technology and player: that crashes the game.

```xs
void main() {
    const int cLoom = 22;
    xsResearchTechnology(cLoom, true, false, 1);
}
```

---

### 848

> **They ask:** Which arguments does xsGetTaskAmount have in XS, and in what order?

**Vitruvius:** `float xsGetTaskAmount(int taskFieldId)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    if (xsObjectTaskAmount(125, 1, 0)) {
        float range = xsGetTaskAmount(cTaskAttrWorkRange);
        xsChatData("Range: " + range);
    }
}
```

---

### 849

> **They ask:** How do I know where in the file I am?

**Vitruvius:** With `xsGetFilePosition`. It gives the byte that is read next, counted from 0.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        int first = xsReadInt();
        xsChatData("Now at byte " + xsGetFilePosition());
        xsCloseFile();
    }
}
```

---

### 850

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> #define cWolf 126
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         float angle = radians(30.0 * i);
>         float x = middle + 10.0 * cos(angle);
>         float y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the constants. XS has no `#define`. A constant is written `const int cKnight = 38;`. All the rest is as you wrote it.

```xs
const int cWolf = 126;

void main() {
    float middle = 0.5 * xsGetMapWidth();
    int missing = 0;
    for (i = 0; < 12) {
        float angle = radians(30.0 * i);
        float x = middle + 10.0 * cos(angle);
        float y = middle + 10.0 * sin(angle);
        int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
        if (wolf == -1) {
            missing = missing + 1;
        }
    }
    xsChatData("Wolves without a place: " + missing);
}
```

---

### 851

> **They ask:** How do I find the formation a unit belongs to?

**Vitruvius:** With `xsGetUnitGroupId`. It gives the number of the formation, and `xsGetGroupMoveTarget` tells where that one is going.

```xs
void main() {
    int formation = xsGetUnitGroupId(101);
}
```

---

### 852

> **They ask:** Which value has 10 / 4 * 2 in XS?

**Vitruvius:** 4. The first number, 10, is an int, so each step is cut to a whole number. The true value is 5; for that, begin with a float: `10.0 / 4 * 2` gives 5.000000.

---

### 853

> **They ask:** 1 / 2.0 gives 0 in xs, bug?

**Vitruvius:** In XS the first number decides what kind the result is. If it is an int, everything behind the point is lost, even when a float follows. Put the float first: `5.5 * 9`, or `100.0 * kills / total`. To begin with an int variable, multiply by 1.0 in front: `1.0 * kills / total`.

---

### 854

> **They ask:** xsDisableRuleGroup arguments?

**Vitruvius:** `void xsDisableRuleGroup(string ruleGroupName)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsDisableRuleGroup("finale");
}
```

---

### 855

> **They ask:** Where is a whole formation marching?

**Vitruvius:** With `xsGetGroupMoveTarget`. Ask with the number of the formation, not of a unit.

```xs
void main() {
    int formation = xsGetUnitGroupId(101);
    vector goal = xsGetGroupMoveTarget(formation);
}
```

---

### 856

> **They ask:** xsGetUnitCivName arguments?

**Vitruvius:** `string xsGetUnitCivName(int unitId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    string people = xsGetUnitCivName(101);
}
```

---

### 857

> **They ask:** How do I know who is about to win?

**Vitruvius:** With `xsGetVictoryPlayer`. In a normal game it gives the player with the highest score. With a wonder or all five relics it is their owner, and in King of the Hill the owner of the monument.

```xs
void main() {
    int leader = xsGetVictoryPlayer();
}
```

---

### 858

> **They ask:** What does `bin` take and give back?

**Vitruvius:** `int bin(string str, int defaultValue)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int flags = bin("1010", 0);
}
```

---

### 859

> **They ask:** How are attack and armor values written in xsEffectAmount?

**Vitruvius:** Attack and armor carry their damage class inside the number: class times 256, plus the value. So 5 pierce attack is `cDamageClassPierce * 256 + 5`.

---

### 860

> **They ask:** How do I list everyone inside a castle?

**Vitruvius:** With `xsGetGarrisonedUnitIds`. It gives an array with the numbers of all who are inside.

```xs
void main() {
    int inside = xsGetGarrisonedUnitIds(350);
    xsChatData("Within the walls: " + xsArrayGetSize(inside));
}
```

---

### 861

> **They ask:** Loom should cost 25 gold and take 5 seconds for everybody. XS please.

**Vitruvius:** `cModifyTech` changes a technology. Loom already costs gold, so its amount can be set.

```xs
const int cLoom = 22;

void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        xsEffectAmount(cModifyTech, cLoom, cAttrSetGoldCost, 25, p);
        xsEffectAmount(cModifyTech, cLoom, cAttrSetTime, 5, p);
    }
}
```

---

### 862

> **They ask:** How do I send a float to the other machines?

**Vitruvius:** With `xsWriteNetFloat`. Write it into the buffer, then send.

```xs
void main() {
    xsResetNetData();
    int at = xsWriteNetFloat(1.5);
}
```

---

### 863

> **They ask:** Signature of `xsGetVictoryType`, please.

**Vitruvius:** `int xsGetVictoryType()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsGetVictoryType() == 1) {
        xsChatData("Conquest: no quarter.");
    }
}
```

---

### 864

> **They ask:** How do I print a percent sign with xsChatData?

**Vitruvius:** A lone `%` in `xsChatData` crashes the game, and there is no way to escape it. Write "50 percent". The sign is allowed only in `%d`, for an int that follows.

---

### 865

> **They ask:** What does `xsModifyUnitTasks` take and give back?

**Vitruvius:** `bool xsModifyUnitTasks(int unitId, int taskId, bool edit)`. It gives back a `bool`. `edit` may be left out. For example:

```xs
void main() {
    xsModifyUnitTasks(101, -1);
}
```

---

### 866

> **They ask:** control point in the centre that pays gold, with xs

**Vitruvius:** It measures how far every cavalry and infantry unit stands from the middle and counts those within 8 tiles. A tie pays nobody. One array is used again each time, for arrays never go away.

```xs
int found = -1;

int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
    int count = 0;
    xsGetPlayerUnitIds(player, family, found);
    for (i = 0; < xsArrayGetSize(found)) {
        vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
        if (dist(here, spot) <= reach) {
            count = count + 1;
        }
    }
    return (count);
}

rule holdTheHill
    active
    minInterval 5
{
    if (found == -1) {
        found = xsArrayCreateInt(1, -1);
    }
    float middle = 0.5 * xsGetMapWidth();
    vector hill = xsVectorSet(middle, middle, 0.0);
    int best = 0;
    int most = 0;
    for (p = 1; <= xsGetNumPlayers()) {
        int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
        if (men > most) {
            most = men;
            best = p;
        } else if (men == most) {
            best = 0;
        }
    }
    if (best > 0) {
        float gold = xsPlayerAttribute(best, cAttributeGold);
        gold = gold + 10.0;
        xsSetPlayerAttribute(best, cAttributeGold, gold);
    }
}
```

---

### 867

> **They ask:** How long is a vector?

**Vitruvius:** With `xsVectorLength`. It gives the length. Take it of the difference of two positions, and you have the way between them.

```xs
void main() {
    vector here = vector(10.0, 10.0, 0.0);
    vector there = vector(13.0, 14.0, 0.0);
    xsChatData("The way is " + xsVectorLength(there - here));
}
```

---

### 868

> **They ask:** My XS array of numbers with a point is too short. Can it grow?

**Vitruvius:** With `xsArrayResizeFloat`. Yes. Give the number of the array and the new length.

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
    xsArrayResizeFloat(list, 16);
}
```

---

### 869

> **They ask:** I know the cosine and need the angle.

**Vitruvius:** With `acos`. It is the inverse of `cos`. Give it a number from -1 to 1, and it answers in radians.

```xs
void main() {
    float angle = acos(0.5);
    xsChatData("The angle is " + degrees(angle));
}
```

---

### 870

> **They ask:** xsOffsetFilePosition arguments?

**Vitruvius:** `bool xsOffsetFilePosition(int dataType, bool forward)`. It gives back a `bool`. `forward` may be left out. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        xsOffsetFilePosition(cOffsetInteger);
        int second = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 871

> **They ask:** why does this xs not load
>
> ```xs
> int record = 0;
>
> string book() {
>     return ("my_scenario");
> }
>
> void loadRecord() {
>     if (xsOpenFile(book())) {
>         record = xsReadInt();
>         xsCloseFile();
>     }
> }
>
> void saveRecord(int score) {
>     if (score <= record) {
>         return;
>     }
>     record = score;
>     if (xsCreateFile(false)) {
>         xsWriteInt(record);
>         xsCloseFile();
>     }
> }
>
> void main() {
>     loadRecord();
>     xsChatData("The record stands at " + record);
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

```xs
int record = 0;

string book() {
    return ("my_scenario");
}

void loadRecord() {
    if (xsOpenFile(book())) {
        record = xsReadInt();
        xsCloseFile();
    }
}

void saveRecord(int score = 0) {
    if (score <= record) {
        return;
    }
    record = score;
    if (xsCreateFile(false)) {
        xsWriteInt(record);
        xsCloseFile();
    }
}

void main() {
    loadRecord();
    xsChatData("The record stands at " + record);
}
```

---

### 872

> **They ask:** I want to change one field of an existing task and keep the rest.

**Vitruvius:** With `xsObjectTaskAmount`. First fetch the task into the hand with this, change the field, then write it back with `edit` set to true.

```xs
void main() {
    bool got = xsObjectTaskAmount(125, 1, 0);
    if (got) {
        xsTaskAmount(cTaskAttrWorkRange, 12.0);
        xsModifyObjectTasks(125, 1, 0, true);
    }
}
```

---

### 873

> **They ask:** How do I queue five archers at an archery range by script?

**Vitruvius:** With `xsTrainObject`. It takes the building's number on the map, the unit's ID and how many. The player pays, and gets only as many as he can afford. Always name the first unit of a line: for an Arbalester, still the Archer.

```xs
void main() {
    int ranges = xsGetPlayerUnitIds(1, 87);
    if (xsArrayGetSize(ranges) > 0) {
        xsTrainObject(xsArrayGetInt(ranges, 0), 4, 5);
    }
}
```

---

### 874

> **They ask:** How do I change one entry in an XS array of texts?

**Vitruvius:** With `xsArraySetString`. The number of the array, the place counted from 0, the new value. The result need not be stored.

```xs
void main() {
    int list = xsArrayCreateString(8, "");
    xsArraySetString(list, 2, "Roma");
}
```

---

### 875

> **They ask:** What does a bool look like in the chat?

**Vitruvius:** As 1 or 0, not as true or false. Use an `if` if you want words.

---

### 876

> **They ask:** Is there a natural logarithm in XS?

**Vitruvius:** With `ln`. Yes, and `log2` and `log10` stand beside it.

```xs
void main() {
    float a = ln(10.0);
}
```

---

### 877

> **They ask:** Signature of `xsVectorSetX`, please.

**Vitruvius:** `vector xsVectorSetX(vector v, float x)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector spot = vector(10.0, 40.0, 0.0);
    spot = xsVectorSetX(spot, 25.0);
    xsChatData("x is now " + xsVectorGetX(spot));
}
```

---

### 878

> **They ask:** In XS, what is the result of `3.0 / 4`?

**Vitruvius:** 0.750000. The first number, 3.0, is a float, and so is the result.

---

### 879

> **They ask:** Houses should cost 10 stone instead of 25 wood. How do I do it in XS?

**Vitruvius:** First the wood cost is taken off with -2, then a stone cost is opened with -1, and last it gets its amount.

```xs
const int cHouse = 70;

void main() {
    xsEffectAmount(cMulAttribute, cHouse, cWoodCost, -2);
    xsEffectAmount(cMulAttribute, cHouse, cStoneCost, -1);
    xsEffectAmount(cSetAttribute, cHouse, cStoneCost, 10);
}
```

---

### 880

> **They ask:** Can the player see this unit?

**Vitruvius:** With `xsUnsyncIsUnitVisible`. It answers for the player at this machine, so it differs from one to the next.

```xs
void main() {
    if (xsUnsyncIsUnitVisible(101)) {
        xsChatData("There they are!");
    }
}
```

---

### 881

> **They ask:** Can I rename a technology for one player?

**Vitruvius:** With `xsSetTechName`. Yes, with the technology, the player and the new name.

```xs
void main() {
    xsSetTechName(22, 1, "Leather Aprons");
}
```

---

### 882

> **They ask:** Count how many tiles of my map are higher than elevation 3, in XS.

**Vitruvius:** Two loops go over all tiles. That is much work at once, so let it run only once, at the start.

```xs
void main() {
    int high = 0;
    int width = xsGetMapWidth();
    int height = xsGetMapHeight();
    for (x = 0; < width) {
        for (y = 0; < height) {
            if (xsGetMapTileAttribute(x, y, cTileElevation) > 3) {
                high = high + 1;
            }
        }
    }
    float share = 100.0 * high / (width * height);
    xsChatData("High tiles: " + high + ", that is " + round(share, 1) + " percent of the map.");
}
```

---

### 883

> **They ask:** Which arguments does strToFloat have in XS, and in what order?

**Vitruvius:** `float strToFloat(string str, float defaultValue)`. It gives back a `float`. `defaultValue` may be left out. For example:

```xs
void main() {
    float speed = strToFloat("1.35", 0.0);
}
```

---

### 884

> **They ask:** Signature of `xsSetViewPosition`, please.

**Vitruvius:** `bool xsSetViewPosition(int playerId, vector position, int duration)`. It gives back a `bool`. `duration` may be left out. For example:

```xs
void main() {
    xsSetViewPosition(-1, vector(60.0, 60.0, 0.0), 2);
}
```

---

### 885

> **They ask:** I want a building to begin a research by itself, and the player should pay for it.

**Vitruvius:** With `xsInitiateResearch`. It takes the number of the building on the map and the technology. The technology must be available and the player must have the money, which is taken from him.

```xs
void main() {
    int centers = xsGetPlayerUnitIds(1, 109);
    if (xsArrayGetSize(centers) > 0) {
        xsInitiateResearch(xsArrayGetInt(centers, 0), 22);
    }
}
```

---

### 886

> **They ask:** Which words may I not use as names of variables in XS?

**Vitruvius:** Some quite common words belong to the language itself: `class`, `group`, `label`, `rule`, `active`, `inactive`, `priority`, `default`, `static`, `export`. Choose another name, such as `family` or `formation`.

---

### 887

> **They ask:** How do I shift bits to the right?

**Vitruvius:** With `bitRsh`. It moves them to the right by the second number.

```xs
void main() {
    int half = bitRsh(64, 1);
}
```

---

### 888

> **They ask:** What does `xsReadInt` take and give back?

**Vitruvius:** `int xsReadInt()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        int level = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 889

> **They ask:** How do I double the melee attack of a unit with cMulAttribute?

**Vitruvius:** Here the value counts in hundredths: `cDamageClassMelee * 256 + 200` doubles it.

---

### 890

> **They ask:** In which building is this unit sitting?

**Vitruvius:** With `xsGetGarrisonedInUnitId`. It gives the number of the building, ram or ship around it.

```xs
void main() {
    int shelter = xsGetGarrisonedInUnitId(101);
}
```

---

### 891

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> int largest(int list = -1) {
>     int best = xsArrayGetInt(list, 0);
>     for (int i = 1; i < xsArrayGetSize(list); i++) {
>         int value = xsArrayGetInt(list, i);
>         if (value > best) {
>             best = value;
>         }
>     }
>     return (best);
> }
>
> void main() {
>     int list = xsArrayCreateInt(4, 0);
>     xsArraySetInt(list, 0, 12);
>     xsArraySetInt(list, 1, 40);
>     xsArraySetInt(list, 2, 7);
>     xsChatData("The largest is " + largest(list));
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
int largest(int list = -1) {
    int best = xsArrayGetInt(list, 0);
    for (i = 1; < xsArrayGetSize(list)) {
        int value = xsArrayGetInt(list, i);
        if (value > best) {
            best = value;
        }
    }
    return (best);
}

void main() {
    int list = xsArrayCreateInt(4, 0);
    xsArraySetInt(list, 0, 12);
    xsArraySetInt(list, 1, 40);
    xsArraySetInt(list, 2, 7);
    xsChatData("The largest is " + largest(list));
}
```

---

### 892

> **They ask:** I have a unit's number on the map. What kind of unit is it?

**Vitruvius:** With `xsGetUnitObjectId`. It gives the ID of its kind in the game's data.

```xs
void main() {
    int kind = xsGetUnitObjectId(101);
    if (kind == 38) {
        xsChatData("A knight!");
    }
}
```

---

### 893

> **They ask:** Signature of `xsGetGoal`, please.

**Vitruvius:** `int xsGetGoal(int id)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int plan = xsGetGoal(10);
}
```

---

### 894

> **They ask:** What does `xsCloseFile` take and give back?

**Vitruvius:** `bool xsCloseFile()`. It gives back a `bool`. It takes nothing. For example:

```xs
void main() {
    if (xsCreateFile(true)) {
        xsWriteInt(1);
        xsCloseFile();
    }
}
```

---

### 895

> **They ask:** What does `xsTrainObject` take and give back?

**Vitruvius:** `bool xsTrainObject(int buildingId, int objectId, int count)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int ranges = xsGetPlayerUnitIds(1, 87);
    if (xsArrayGetSize(ranges) > 0) {
        xsTrainObject(xsArrayGetInt(ranges, 0), 4, 5);
    }
}
```

---

### 896

> **They ask:** Which number do I give xsEffectAmount to set bonus attack against archers to 6?

**Vitruvius:** 3846: the class times 256 plus the value, 15 × 256 + 6. In the script it reads better as `cDamageClassArchers * 256 + 6`, with the attribute `cAttack`.

---

### 897

> **They ask:** I want to lower the pierce armor of a unit by 4 in XS. Which value?

**Vitruvius:** -772, with `cAddAttribute` and `cArmor`. Build the number for 4 first and turn the sign of the whole: `(cDamageClassPierce * 256 + 4) * -1`. A minus before the 4 alone would be wrong.

---

### 898

> **They ask:** My XS array of yes and no is too short. Can it grow?

**Vitruvius:** With `xsArrayResizeBool`. Yes. Give the number of the array and the new length.

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
    xsArrayResizeBool(list, 16);
}
```

---

### 899

> **They ask:** xsArrayCreateInt arguments?

**Vitruvius:** `int xsArrayCreateInt(int size, int defaultValue, string uniqueName)`. It gives back an `int`. `defaultValue` and `uniqueName` may be left out. For example:

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
}
```

---

### 900

> **They ask:** How do I raise a number to a power? There is no ^ for it.

**Vitruvius:** With `pow`. The first number is raised to the second.

```xs
void main() {
    float cube = pow(3.0, 3.0);
    xsChatData("The cube is " + cube);
}
```

---

### 901

> **They ask:** Is there something like Python's f-string?

**Vitruvius:** With `fstr`. Yes. Names of variables in braces are replaced by their values. Only names, no sums.

```xs
void main() {
    string who = "Iulius";
    int gold = 250;
    xsChatData(fstr("{who} has {gold} gold."));
}
```

---

### 902

> **They ask:** My static counter never rises in a function that calls itself.

**Vitruvius:** In a function that calls itself a `static` variable keeps its first value. Use a global variable for the count.

---

### 903

> **They ask:** How do I know that every rule of a group is on?

**Vitruvius:** With `xsIsRuleGroupEnabled`. It answers true only if all the rules of the group are awake.

```xs
void main() {
    if (xsIsRuleGroupEnabled("finale")) {
        xsChatData("The last battle has begun.");
    }
}
```

---

### 904

> **They ask:** My second array cannot be created. Both are called "list".

**Vitruvius:** The name of an array may be used only once in a game, and the second attempt fails. Leave the name out, or give each its own.

---

### 905

> **They ask:** Does xsDumpArrays print my arrays?

**Vitruvius:** With `xsDumpArrays`. It was meant to, but at present it does nothing. Write the values to the chat in a loop instead.

```xs
void main() {
    int list = xsArrayCreateInt(3, 5);
    for (i = 0; < 3) {
        xsChatData("Value " + xsArrayGetInt(list, i));
    }
}
```

---

### 906

> **They ask:** If a player's last Town Center falls, he has 3 minutes to build a new one or he loses. XS for up to 8 players.

**Vitruvius:** An array remembers for each player since when he has been without a Town Center. -1 means that he has one.

```xs
const int cTownCenter = 109;
int since = -1;

void main() {
    since = xsArrayCreateInt(9, -1);
}

rule homeless
    active
    minInterval 5
{
    int now = xsGetGameTime();
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        if (xsGetObjectCount(p, cTownCenter) > 0) {
            xsArraySetInt(since, p, -1);
        } else if (xsArrayGetInt(since, p) == -1) {
            xsArraySetInt(since, p, now);
            xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
        } else if (now - xsArrayGetInt(since, p) >= 180) {
            xsDeclareVictory(p, false);
        }
    }
}
```

---

### 907

> **They ask:** Which values does i take in `for (i = 8; > 4)` in XS, and how often does the loop run?

**Vitruvius:** 8, 7, 6, 5: 4 times. The 4 itself is not reached. The step is always 1, here downwards.

---

### 908

> **They ask:** Can I send a position over the network?

**Vitruvius:** With `xsWriteNetVector`. Yes, a vector goes into the buffer whole.

```xs
void main() {
    xsResetNetData();
    int at = xsWriteNetVector(xsUnsyncGetViewPosition());
}
```

---

### 909

> **They ask:** How do I make an array of yes and no in XS?

**Vitruvius:** With `xsArrayCreateBool`. Give its length and the value that fills it at first. You get back the number of the array, always an `int`, whatever is inside. Make it once and not in a rule, for arrays never go away.

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
}
```

---

### 910

> **They ask:** bitCastToInt arguments?

**Vitruvius:** `int bitCastToInt(float number)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    float packed = bitCastToFloat(8000);
    int sound = bitCastToInt(packed);
}
```

---

### 911

> **They ask:** I want to set objects in a circle. How do I get the sine?

**Vitruvius:** With `sin`. It takes the angle in radians, not in degrees. A full circle is about 6.2832.

```xs
void main() {
    float angle = 1.5708;
    float y = 60.0 + 20.0 * sin(angle);
}
```

---

### 912

> **They ask:** Signature of `xsGetUnitObjectId`, please.

**Vitruvius:** `int xsGetUnitObjectId(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int kind = xsGetUnitObjectId(101);
    if (kind == 38) {
        xsChatData("A knight!");
    }
}
```

---

### 913

> **They ask:** Which values does i take in `for (i = 1; <= 8)` in XS, and how often does the loop run?

**Vitruvius:** 1, 2, 3, 4, 5, 6, 7, 8: 8 times. The 8 itself is included. The step is always 1.

---

### 914

> **They ask:** Give archers of player 3 two more pierce attack in XS.

**Vitruvius:** Attack carries its damage class in the number: class times 256, plus the value.

```xs
const int cArcher = 4;

int packed(int family = 0, int value = 0) {
    return (family * 256 + value);
}

void main() {
    xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
}
```

---

### 915

> **They ask:** Do I have to write 5.0 when a function wants a float?

**Vitruvius:** Yes. XS does not turn your 5 into 5.0 on the way in, so the function goes on reckoning in ints. Pass `5.0`, and for an int variable `1.0 * count`. The same is true of `return`.

---

### 916

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         float angle = radians(30.0 * i);
>         float x = middle + 10.0 * cos(angle);
>         float y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     printf("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the output. The chat is reached with `xsChatData`. All the rest is as you wrote it.

```xs
const int cWolf = 126;

void main() {
    float middle = 0.5 * xsGetMapWidth();
    int missing = 0;
    for (i = 0; < 12) {
        float angle = radians(30.0 * i);
        float x = middle + 10.0 * cos(angle);
        float y = middle + 10.0 * sin(angle);
        int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
        if (wolf == -1) {
            missing = missing + 1;
        }
    }
    xsChatData("Wolves without a place: " + missing);
}
```

---

### 917

> **They ask:** xsUnsyncGetViewPosition arguments?

**Vitruvius:** `vector xsUnsyncGetViewPosition(int playerId)`. It gives back a `vector`. `playerId` may be left out. For example:

```xs
void main() {
    vector view = xsUnsyncGetViewPosition();
}
```

---

### 918

> **They ask:** What does `xsGetGroupMoveTarget` take and give back?

**Vitruvius:** `vector xsGetGroupMoveTarget(int groupId)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    int formation = xsGetUnitGroupId(101);
    vector goal = xsGetGroupMoveTarget(formation);
}
```

---

### 919

> **They ask:** How do I change where a unit is trained when it has two places?

**Vitruvius:** First say which entry you mean: set `cTrainLocationsEntryMod` to its index, counted from 0. Then set `cTrainLocation` to the building.

---

### 920

> **They ask:** How can I start a rule that was written as inactive?

**Vitruvius:** With `xsEnableRule`. Give it the rule's name in double quotes. A rule marked `inactive` waits for exactly this call.

```xs
void main() {
    xsEnableRule("taxes");
}
```

---

### 921

> **They ask:** What does `xsHasResearchedLocalTechnology` take and give back?

**Vitruvius:** `bool xsHasResearchedLocalTechnology(int buildingId, int localTechId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int building = 350;
    int localTech = 1000;
    if (xsHasResearchedLocalTechnology(building, localTech)) {
        xsChatData("This one is ready.");
    }
}
```

---

### 922

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> #define cTownCenter 109
> int since = -1;
>
> void main() {
>     since = xsArrayCreateInt(9, -1);
> }
>
> rule homeless
>     active
>     minInterval 5
> {
>     int now = xsGetGameTime();
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         if (xsGetObjectCount(p, cTownCenter) > 0) {
>             xsArraySetInt(since, p, -1);
>         } else if (since[p] == -1) {
>             xsArraySetInt(since, p, now);
>             xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
>         } else if (now - since[p] >= 180) {
>             xsDeclareVictory(p, false);
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `!` for "not". Compare with `== false`.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cTownCenter = 109;
int since = -1;

void main() {
    since = xsArrayCreateInt(9, -1);
}

rule homeless
    active
    minInterval 5
{
    int now = xsGetGameTime();
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        if (xsGetObjectCount(p, cTownCenter) > 0) {
            xsArraySetInt(since, p, -1);
        } else if (xsArrayGetInt(since, p) == -1) {
            xsArraySetInt(since, p, now);
            xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
        } else if (now - xsArrayGetInt(since, p) >= 180) {
            xsDeclareVictory(p, false);
        }
    }
}
```

---

### 923

> **They ask:** How do I set the gather point of a building?

**Vitruvius:** With `xsSetUnitGatherPoint`. Give the place. A unit's number as third argument sets it on that unit, and then the place does not matter.

```xs
void main() {
    xsSetUnitGatherPoint(350, vector(55.0, 60.0, 0.0));
}
```

---

### 924

> **They ask:** I want to lower the melee attack of a unit by 12 in XS. Which value?

**Vitruvius:** -1036, with `cAddAttribute` and `cAttack`. Build the number for 12 first and turn the sign of the whole: `(cDamageClassMelee * 256 + 12) * -1`. A minus before the 12 alone would be wrong.

---

### 925

> **They ask:** xsSetRuleMinInterval arguments?

**Vitruvius:** `void xsSetRuleMinInterval(string ruleName, int interval)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetRuleMinInterval("taxes", 60);
}
```

---

### 926

> **They ask:** How do I copy a task from one single unit?

**Vitruvius:** With `xsUnitTaskAmount`. It fetches the task of that unit into the hand.

```xs
void main() {
    xsUnitTaskAmount(101, 0);
}
```

---

### 927

> **They ask:** Which arguments does xsSetUnitGatherPoint have in XS, and in what order?

**Vitruvius:** `bool xsSetUnitGatherPoint(int buildingId, vector position, int unitId)`. It gives back a `bool`. `unitId` may be left out. For example:

```xs
void main() {
    xsSetUnitGatherPoint(350, vector(55.0, 60.0, 0.0));
}
```

---

### 928

> **They ask:** xsSetRuleMinIntervalSelf arguments?

**Vitruvius:** `void xsSetRuleMinIntervalSelf(int interval)`. It gives nothing back. Every argument must be given. For example:

```xs
int pause = 30;

rule sentry
    active
    minInterval 30
{
    if (pause > 5) {
        pause = pause - 5;
    }
    xsSetRuleMinIntervalSelf(pause);
}
```

---

### 929

> **They ask:** What does `xsChatData("It is " + (6 * 1.2));` show in XS?

**Vitruvius:** 7. The first number, 6, is an int, so each step is cut to a whole number. The true value is 7.2; for that, begin with a float: `6.0 * 1.2` gives 7.200000.

---

### 930

> **They ask:** Which arguments does xsGetUnitCharge have in XS, and in what order?

**Vitruvius:** `float xsGetUnitCharge(int unitId)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float charge = xsGetUnitCharge(101);
}
```

---

### 931

> **They ask:** What does `xsGetCivName` take and give back?

**Vitruvius:** `string xsGetCivName(int civId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    xsChatData("The " + xsGetCivName(cFranks) + " are coming.");
}
```

---

### 932

> **They ask:** Which arguments does xsResearchTechnology have in XS, and in what order?

**Vitruvius:** `bool xsResearchTechnology(int techId, bool force, bool techAvailable, int playerId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    const int cLoom = 22;
    xsResearchTechnology(cLoom, true, false, 1);
}
```

---

### 933

> **They ask:** What will I see when this script runs?
>
> ```xs
> void main() {
>     int age = 1;
>     switch (age) {
>         case 1: {
>             xsChatData("Feudal");
>         }
>         case 2: {
>             xsChatData("Castle");
>         }
>     }
> }
> ```

**Vitruvius:** Only Feudal. A `case` in XS does not fall through to the next, so no `break` is needed.

---

### 934

> **They ask:** Signature of `strSubstring`, please.

**Vitruvius:** `string strSubstring(string str, int start, int end)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string part = strSubstring("Vitruvius", 0, 4);
}
```

---

### 935

> **They ask:** Signature of `ord`, please.

**Vitruvius:** `int ord(string character)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int code = ord("A");
}
```

---

### 936

> **They ask:** All computer players should ally against the human players after 10 minutes. XS.

**Vitruvius:** It looks who is a computer and who a human, makes the computers friends and the humans their enemies. The last argument makes the other side answer in kind.

```xs
rule league
    active
    minInterval 5
{
    if (xsGetGameTime() < 600) {
        return;
    }
    for (a = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerType(a) != cPlayerTypeComputer) {
            continue;
        }
        for (b = 1; <= xsGetNumPlayers()) {
            if (a == b) {
                continue;
            }
            if (xsGetPlayerType(b) == cPlayerTypeComputer) {
                xsSetDiplomacy(a, b, cDiplomacyAlly, true);
            } else {
                xsSetDiplomacy(a, b, cDiplomacyEnemy, true);
            }
        }
    }
    xsChatData("The machines have made a league.");
    xsDisableSelf();
}
```

---

### 937

> **They ask:** strRemoveSuffix arguments?

**Vitruvius:** `string strRemoveSuffix(string str, string suffix)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string name = strRemoveSuffix("italia.rms", ".rms");
}
```

---

### 938

> **They ask:** My loaded numbers are nonsense. What did I do wrong?

**Vitruvius:** With `xsReadInt`. The reader never checks the kind. If a float was written and you read an int, you get rubbish. Read in the order and with the kinds of the writing.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        int level = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 939

> **They ask:** Which values does i take in `for (i = 0; < 100)` in XS, and how often does the loop run?

**Vitruvius:** 0, 1, 2 and so on to 99: 100 times. The 100 itself is not reached. The step is always 1.

---

### 940

> **They ask:** Translate this C#-like code to XS for Age of Empires II.
>
> ```xs
> #define cSpearman 93
>
> void main() {
>     for (int i = 0; i < 2; i++) {
>         for (int j = 0; j < 2; j++) {
>             float x = 78.0 + 4 * i;
>             float y = 78.0 + 4 * j;
>             int guard = xsCreateUnit(cSpearman, 0, vector(x, y, 0.0));
>             if (guard == -1) {
>                 xsChatData("No room for a guard at " + x + ", " + y);
>             }
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cSpearman = 93;

void main() {
    for (i = 0; < 2) {
        for (j = 0; < 2) {
            float x = 78.0 + 4 * i;
            float y = 78.0 + 4 * j;
            int guard = xsCreateUnit(cSpearman, 0, xsVectorSet(x, y, 0.0));
            if (guard == -1) {
                xsChatData("No room for a guard at " + x + ", " + y);
            }
        }
    }
}
```

---

### 941

> **They ask:** I wrote this as I would in C#. Turn it into real XS, please.
>
> ```xs
> int closest(int player, int family, vector spot) {
>     int list = xsGetPlayerUnitIds(player, family);
>     int best = -1;
>     float least = 9999.0;
>     for (i = 0; < xsArrayGetSize(list)) {
>         int unit = list[i];
>         float way = dist(xsGetUnitPosition(unit), spot);
>         if (way < least) {
>             least = way;
>             best = unit;
>         }
>     }
>     return best;
> }
>
> void main() {
>     int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
>     if (found != -1) {
>         xsSetUnitCaption(found, "Nearest");
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.

The whole script, mended:

```xs
int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
    int list = xsGetPlayerUnitIds(player, family);
    int best = -1;
    float least = 9999.0;
    for (i = 0; < xsArrayGetSize(list)) {
        int unit = xsArrayGetInt(list, i);
        float way = dist(xsGetUnitPosition(unit), spot);
        if (way < least) {
            least = way;
            best = unit;
        }
    }
    return (best);
}

void main() {
    int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
    if (found != -1) {
        xsSetUnitCaption(found, "Nearest");
    }
}
```

---

### 942

> **They ask:** Which arguments does xsReadNetInt have in XS, and in what order?

**Vitruvius:** `int xsReadNetInt()`. It gives back an `int`. It takes nothing. For example:

```xs
void receive(int sender = 0) {
    int value = xsReadNetInt();
}

void main() {
    xsSendNetData("receive");
}
```

---

### 943

> **They ask:** Two rules run at the same moment and I want one of them to go first.

**Vitruvius:** With `xsSetRulePriority`. Rules run from the highest priority to the lowest, and this changes the priority of a rule by its name.

```xs
void main() {
    xsSetRulePriority("taxes", 90);
}
```

---

### 944

> **They ask:** xsGetMapSeed arguments?

**Vitruvius:** `int xsGetMapSeed()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    xsChatData("Seed: " + xsGetMapSeed());
}
```

---

### 945

> **They ask:** Which arguments does xsArrayCreateString have in XS, and in what order?

**Vitruvius:** `int xsArrayCreateString(int size, string defaultValue, string uniqueName)`. It gives back an `int`. `defaultValue` and `uniqueName` may be left out. For example:

```xs
void main() {
    int list = xsArrayCreateString(8, "");
}
```

---

### 946

> **They ask:** Is there a tangent function?

**Vitruvius:** With `tan`. There is, and like the others it takes radians.

```xs
void main() {
    float slope = tan(0.7854);
}
```

---

### 947

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> void main() {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         float gold = xsPlayerAttribute(p, cAttributeGold);
>         gold = gold + 200.0;
>         xsSetPlayerAttribute(p, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        float gold = xsPlayerAttribute(p, cAttributeGold);
        gold = gold + 200.0;
        xsSetPlayerAttribute(p, cAttributeGold, gold);
    }
}
```

---

### 948

> **They ask:** I need to round up but keep a float.

**Vitruvius:** With `ceil`. It rounds up and gives a float back. If you want an int, take `xsCeilToInt`.

```xs
void main() {
    float rows = ceil(7.2);
}
```

---

### 949

> **They ask:** How do I get the logarithm to base 10?

**Vitruvius:** With `log10`. With this one.

```xs
void main() {
    float a = log10(1000.0);
}
```

---

### 950

> **They ask:** random reward every two minutes, 1 in 6 chance of a knight

**Vitruvius:** The upper end of `xsGetRandomNumberLH` never comes, so 1 to 6 is written 1, 7. If there is no room for the knight, the player hears of it.

```xs
const int cKnight = 38;

rule fortuna
    active
    minInterval 120
{
    for (p = 1; <= xsGetNumPlayers()) {
        int roll = xsGetRandomNumberLH(1, 7);
        if (roll == 6) {
            int knight = xsCreateUnit(cKnight, p, xsVectorSet(60.0 + p, 60.0, 0.0));
            if (knight == -1) {
                xsChatData("Fortune smiles on " + xsGetPlayerName(p) + ", but there is no room.");
            } else {
                xsChatData("Fortune smiles on " + xsGetPlayerName(p));
            }
        }
    }
}
```

---

### 951

> **They ask:** What does `bitLsh` take and give back?

**Vitruvius:** `int bitLsh(int x, int y)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int flag = bitLsh(1, 4);
}
```

---

### 952

> **They ask:** Signature of `xsSetUnitBuildPoints`, please.

**Vitruvius:** `bool xsSetUnitBuildPoints(int unitId, float value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetUnitBuildPoints(350, 50.0);
}
```

---

### 953

> **They ask:** I wrote static int total = 0; at the top of my file and now nothing runs, without any error.

**Vitruvius:** `static` outside a function stops the whole script in silence. A global variable remembers its value anyway, so write only `int total = 0;`.

---

### 954

> **They ask:** My AI calculates something in XS. How do I hand the result back to the rules?

**Vitruvius:** With `xsSetGoal`. Write it into a goal. The rules then test it with `(goal 10 3)`.

```xs
void main() {
    xsSetGoal(10, 3);
}
```

---

### 955

> **They ask:** How do I research a local technology at one building by script?

**Vitruvius:** With `xsResearchLocalTechnology`. Give the building's number on the map and the technology. It must be available there.

```xs
void main() {
    int building = 350;
    int localTech = 1000;
    xsResearchLocalTechnology(building, localTech);
}
```

---

### 956

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> const int cSpearman = 93;
>
> void main() {
>     for (i = 0; < 2) {
>         for (j = 0; < 2) {
>             float x = 78.0 + 4 * i;
>             float y = 78.0 + 4 * j;
>             int guard = xsCreateUnit(cSpearman, 0, vector(x, y, 0.0));
>             if (guard == -1) {
>                 xsChatData("No room for a guard at " + x + ", " + y);
>             }
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the vector. `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`. All the rest is as you wrote it.

```xs
const int cSpearman = 93;

void main() {
    for (i = 0; < 2) {
        for (j = 0; < 2) {
            float x = 78.0 + 4 * i;
            float y = 78.0 + 4 * j;
            int guard = xsCreateUnit(cSpearman, 0, xsVectorSet(x, y, 0.0));
            if (guard == -1) {
                xsChatData("No room for a guard at " + x + ", " + y);
            }
        }
    }
}
```

---

### 957

> **They ask:** Why must a sound event pass through a strange function before xsEffectAmount takes it?

**Vitruvius:** With `bitCastToFloat`. `xsEffectAmount` takes only a float. Some attributes, sound events among them, are really whole numbers, and this hands over the same bits unchanged under the name of a float. It does not convert 5 into 5.0; an assignment does that.

```xs
void main() {
    int sound = 8000;
    float packed = bitCastToFloat(sound);
}
```

---

### 958

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         double food = xsPlayerAttribute(p, cAttributeFood);
>         food += 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `!` for "not". Compare with `== false`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
rule breadForAll
    active
    minInterval 60
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float food = xsPlayerAttribute(p, cAttributeFood);
        food = food + 50.0;
        xsSetPlayerAttribute(p, cAttributeFood, food);
    }
}
```

---

### 959

> **They ask:** Signature of `xsGetObjectCount`, please.

**Vitruvius:** `int xsGetObjectCount(int playerId, int objectOrClassId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    xsChatData("Houses: " + xsGetObjectCount(1, 70));
}
```

---

### 960

> **They ask:** Tell everyone once when somebody has 2000 gold.

**Vitruvius:** It looks every five seconds. When it has found someone it speaks once and puts itself to sleep.

```xs
rule goldenFleece
    active
    minInterval 5
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
            xsChatData(xsGetPlayerName(p) + " is as rich as Crassus.");
            xsDisableSelf();
            break;
        }
    }
}
```

---

### 961

> **They ask:** How does XS read a goal of my AI?

**Vitruvius:** With `xsGetGoal`. It gives the value of the goal with that number, for the AI that runs the script.

```xs
void main() {
    int plan = xsGetGoal(10);
}
```

---

### 962

> **They ask:** How do I print the name of a damage class?

**Vitruvius:** With `xsGetDamageClassName`. It takes the number of the class.

```xs
void main() {
    string name = xsGetDamageClassName(cDamageClassPierce);
}
```

---

### 963

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> rule harvestFeast
>     active
>     minInterval 5
> {
>     if (xsGetGameTime() < 900) {
>         return;
>     }
>     int best = 1;
>     int most = -1;
>     for (p = 1; <= xsGetNumPlayers()) {
>         int count = xsGetObjectCount(p, cVillagerClass);
>         if (count > most) {
>             most = count;
>             best = p;
>         }
>     }
>     float gold = xsPlayerAttribute(best, cAttributeGold);
>     gold += 1000.0;
>     xsSetPlayerAttribute(best, cAttributeGold, gold);
>     xsChatData(xsGetPlayerName(best) + " has the most villagers and is paid in gold.");
>     xsDisableSelf();
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
rule harvestFeast
    active
    minInterval 5
{
    if (xsGetGameTime() < 900) {
        return;
    }
    int best = 1;
    int most = -1;
    for (p = 1; <= xsGetNumPlayers()) {
        int count = xsGetObjectCount(p, cVillagerClass);
        if (count > most) {
            most = count;
            best = p;
        }
    }
    float gold = xsPlayerAttribute(best, cAttributeGold);
    gold = gold + 1000.0;
    xsSetPlayerAttribute(best, cAttributeGold, gold);
    xsChatData(xsGetPlayerName(best) + " has the most villagers and is paid in gold.");
    xsDisableSelf();
}
```

---

### 964

> **They ask:** bitRsh arguments?

**Vitruvius:** `int bitRsh(int x, int y)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int half = bitRsh(64, 1);
}
```

---

### 965

> **They ask:** How do I set a flag in a number without |?

**Vitruvius:** With `bitOr`. It joins the bits of two numbers.

```xs
void main() {
    int flags = bitOr(1, 4);
}
```

---

### 966

> **They ask:** Make knights of all players faster but weaker, by XS. Ten percent more speed, 20 hitpoints less.

**Vitruvius:** Without a player at the end `xsEffectAmount` holds for everyone but Gaia. The speed is multiplied, the hitpoints are added to, with a negative number.

```xs
const int cKnight = 38;

void main() {
    xsEffectAmount(cMulAttribute, cKnight, cMovementSpeed, 1.1);
    xsEffectAmount(cAddAttribute, cKnight, cHitpoints, -20);
}
```

---

### 967

> **They ask:** Which arguments does bitNot have in XS, and in what order?

**Vitruvius:** `int bitNot(int x)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int mask = bitNot(4);
}
```

---

### 968

> **They ask:** Which arguments does xsSetPlayerCivName have in XS, and in what order?

**Vitruvius:** `bool xsSetPlayerCivName(int playerId, string name)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetPlayerCivName(1, "Gauls");
}
```

---

### 969

> **They ask:** What does `xsSetRuleMaxInterval` take and give back?

**Vitruvius:** `void xsSetRuleMaxInterval(string ruleName, int interval)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetRuleMaxInterval("taxes", 90);
}
```

---

### 970

> **They ask:** In XS, which of a player's villagers stands nearest to a given point? Write a function.

**Vitruvius:** It goes through all of them and keeps the one with the shortest way. If the player has none it gives -1, so test for that.

```xs
int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
    int list = xsGetPlayerUnitIds(player, family);
    int best = -1;
    float least = 9999.0;
    for (i = 0; < xsArrayGetSize(list)) {
        int unit = xsArrayGetInt(list, i);
        float way = dist(xsGetUnitPosition(unit), spot);
        if (way < least) {
            least = way;
            best = unit;
        }
    }
    return (best);
}

void main() {
    int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
    if (found != -1) {
        xsSetUnitCaption(found, "Nearest");
    }
}
```

---

[Back to the list](README.md)
