# The language XS: its functions, its laws, and the false friends from C, page 6 of 7

### 703

> **They ask:** Signature of `xsDeclareVictory`, please.

**Vitruvius:** `void xsDeclareVictory(int playerId, bool victory)`. It gives nothing back. `victory` may be left out. For example:

```xs
void main() {
    xsDeclareVictory(1, true);
}
```

---

### 704

> **They ask:** How do I get the name of a unit type from its ID?

**Vitruvius:** With `xsGetObjectName`. It takes the ID and a player, for an upgrade can change the name.

```xs
void main() {
    xsChatData("You may build a " + xsGetObjectName(12, 1));
}
```

---

### 705

> **They ask:** Where on the map does a unit stand?

**Vitruvius:** With `xsGetUnitPosition`. It gives a vector. Take x and y out with `xsVectorGetX` and `xsVectorGetY`.

```xs
void main() {
    vector spot = xsGetUnitPosition(101);
    xsChatData("x " + xsVectorGetX(spot) + ", y " + xsVectorGetY(spot));
}
```

---

### 706

> **They ask:** How do I delete a unit from the map?

**Vitruvius:** With `xsRemoveUnit`. It takes the unit's number on the map. Ask first whether it is still there.

```xs
void main() {
    if (xsDoesUnitExist(101)) {
        xsRemoveUnit(101);
    }
}
```

---

### 707

> **They ask:** What does `xsResearchLocalTechnology` take and give back?

**Vitruvius:** `bool xsResearchLocalTechnology(int buildingId, int localTechId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int building = 350;
    int localTech = 1000;
    xsResearchLocalTechnology(building, localTech);
}
```

---

### 708

> **They ask:** How do I find out whether a unit on the map is cavalry?

**Vitruvius:** With `xsGetUnitClass`. It gives the class. Compare it with the names that end in `Class`.

```xs
void main() {
    if (xsGetUnitClass(101) == cCavalryClass) {
        xsChatData("It rides.");
    }
}
```

---

### 709

> **They ask:** What happens if I forget i++ in a while loop?

**Vitruvius:** The loop never ends, and the game can crash with it. In every `while`, look first for the line that brings the end nearer.

---

### 710

> **They ask:** Which arguments does xsGetObjectAttributeName have in XS, and in what order?

**Vitruvius:** `string xsGetObjectAttributeName(int attributeId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    string name = xsGetObjectAttributeName(cHitpoints);
}
```

---

### 711

> **They ask:** Signature of `xsArrayResizeBool`, please.

**Vitruvius:** `bool xsArrayResizeBool(int arrayId, int newSize)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
    xsArrayResizeBool(list, 16);
}
```

---

### 712

> **They ask:** What is the easiest way to test an XS script?

**Vitruvius:** In a custom scenario. Put the script's name on the `Map` tab, add a Script Call effect and click on it: green means no errors, otherwise you see a message.

---

### 713

> **They ask:** Which arguments does xsGetMapTileAttribute have in XS, and in what order?

**Vitruvius:** `int xsGetMapTileAttribute(int x, int y, int attributeId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int ground = xsGetMapTileAttribute(40, 40, cTileTerrainId);
}
```

---

### 714

> **They ask:** How do I know whether my hero still lives?

**Vitruvius:** With `xsDoesUnitExist`. It answers true while a unit with that number is on the map.

```xs
void main() {
    int hero = 101;
    if (xsDoesUnitExist(hero) == false) {
        xsChatData("The hero has fallen.");
    }
}
```

---

### 715

> **They ask:** Signature of `strReplace`, please.

**Vitruvius:** `string strReplace(string str, string target, string replacement, int max)`. It gives back a `string`. `max` may be left out. For example:

```xs
void main() {
    string line = strReplace("Ave Gaius", "Gaius", "Iulius");
}
```

---

### 716

> **They ask:** Which arguments does xsArrayGetInt have in XS, and in what order?

**Vitruvius:** `int xsArrayGetInt(int arrayId, int index)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
    int third = xsArrayGetInt(list, 2);
}
```

---

### 717

> **They ask:** What does `strSplit` take and give back?

**Vitruvius:** `int strSplit(string str, string delimiter, int max)`. It gives back an `int`. `delimiter` may be left out. For example:

```xs
void main() {
    int parts = strSplit("gold,wood,stone", ",", 10);
    for (i = 0; < xsArrayGetSize(parts)) {
        xsChatData("Part: " + xsArrayGetString(parts, i));
    }
}
```

---

### 718

> **They ask:** round arguments?

**Vitruvius:** `float round(float x, int places)`. It gives back a `float`. `places` may be left out. For example:

```xs
void main() {
    float share = 100.0 / 3;
    xsChatData("Each gets " + round(share, 1));
}
```

---

### 719

> **They ask:** How do I read the network buffer from the beginning?

**Vitruvius:** With `xsSetReadNetDataPosition`. Set the place of reading to 0.

```xs
void main() {
    xsSetReadNetDataPosition(0);
}
```

---

### 720

> **They ask:** i want a food income for everybody every 60 seconds, xs please

**Vitruvius:** A rule with `minInterval 60` comes back every minute. The defeated get nothing.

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

### 721

> **They ask:** How do I describe a new task for a unit?

**Vitruvius:** With `xsTaskAmount`. XS keeps one task in hand for the whole script. You fill its fields one after another with this, then `xsTask` or `xsModifyObjectTasks` gives it to an object. Set every field that matters, or the last one's values linger.

```xs
void main() {
    xsResetTaskAmount();
    xsTaskAmount(cTaskAttrWorkValue1, 2.0);
    xsTaskAmount(cTaskAttrWorkRange, 5.0);
}
```

---

### 722

> **They ask:** I wrote this as I would in C#. Turn it into real XS, please.
>
> ```xs
> #define cRider 448
> int wave = 0;
> int riders = -1;
>
> rule raid
>     active
>     minInterval 180
> {
>     wave += 1;
>     int placed = 0;
>     if (riders == -1) {
>         riders = xsArrayCreateInt(1, -1);
>     }
>     xsArrayResizeInt(riders, wave + 2);
>     for (int i = 0; i < wave + 2; i++) {
>         int rider = xsCreateUnit(cRider, 2, vector(5.0 + i, 5.0, 0.0));
>         if (rider != -1) {
>             xsArraySetInt(riders, placed, rider);
>             placed += 1;
>         }
>     }
>     if (placed > 0) {
>         xsArrayResizeInt(riders, placed);
>         xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
>         xsChatData("Wave %d is riding!", wave);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cRider = 448;
int wave = 0;
int riders = -1;

rule raid
    active
    minInterval 180
{
    wave = wave + 1;
    int placed = 0;
    if (riders == -1) {
        riders = xsArrayCreateInt(1, -1);
    }
    xsArrayResizeInt(riders, wave + 2);
    for (i = 0; < wave + 2) {
        int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
        if (rider != -1) {
            xsArraySetInt(riders, placed, rider);
            placed = placed + 1;
        }
    }
    if (placed > 0) {
        xsArrayResizeInt(riders, placed);
        xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
        xsChatData("Wave %d is riding!", wave);
    }
}
```

---

### 723

> **They ask:** What does `abs` take and give back?

**Vitruvius:** `float abs(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float gap = abs(12.0 - 20.0);
    xsChatData("The gap is " + gap);
}
```

---

### 724

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> #define cArcher 4
>
> int packed(int family, int value) {
>     return family * 256 + value;
> }
>
> void main() {
>     xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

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

### 725

> **They ask:** I'd like all players to begin with 200 more gold. Can you write that as an .xs file?

**Vitruvius:** `main` runs once at the start. It reads what each player has and writes the sum, because `xsSetPlayerAttribute` sets and does not add.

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

### 726

> **They ask:** How do I change one entry in an XS array of whole numbers?

**Vitruvius:** With `xsArraySetInt`. The number of the array, the place counted from 0, the new value. The result need not be stored.

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
    xsArraySetInt(list, 2, 25);
}
```

---

### 727

> **They ask:** day and night change with colour mood

**Vitruvius:** Two rules, one for each change. Both let the light change over a whole minute and then sleep.

```xs
rule nightfall
    active
    minInterval 5
{
    if (xsGetGameTime() >= 1200) {
        xsSetColorMood(cColorMoodNight, 60);
        xsDisableSelf();
    }
}

rule morning
    active
    minInterval 5
{
    if (xsGetGameTime() >= 1800) {
        xsSetColorMood(cColorMoodDefault, 60);
        xsDisableSelf();
    }
}
```

---

### 728

> **They ask:** Can I write a rule inside main()?

**Vitruvius:** No. A rule stands on its own beside the functions. `main` may wake it with `xsEnableRule("name");`.

---

### 729

> **They ask:** How do I read the x of a vector? v.x gives an error.

**Vitruvius:** With `xsVectorGetX`. A vector has no members with a dot in XS. This function takes out its first number.

```xs
void main() {
    vector spot = vector(12.5, 40.0, 0.0);
    float x = xsVectorGetX(spot);
    xsChatData("x is " + x);
}
```

---

### 730

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> const int cRider = 448;
> int wave = 0;
> int riders = -1;
>
> rule raid
>     active
>     minInterval 180
> {
>     wave += 1;
>     int placed = 0;
>     if (riders == -1) {
>         riders = xsArrayCreateInt(1, -1);
>     }
>     xsArrayResizeInt(riders, wave + 2);
>     for (i = 0; < wave + 2) {
>         int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
>         if (rider != -1) {
>             xsArraySetInt(riders, placed, rider);
>             placed += 1;
>         }
>     }
>     if (placed > 0) {
>         xsArrayResizeInt(riders, placed);
>         xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
>         xsChatData("Wave %d is riding!", wave);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
const int cRider = 448;
int wave = 0;
int riders = -1;

rule raid
    active
    minInterval 180
{
    wave = wave + 1;
    int placed = 0;
    if (riders == -1) {
        riders = xsArrayCreateInt(1, -1);
    }
    xsArrayResizeInt(riders, wave + 2);
    for (i = 0; < wave + 2) {
        int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
        if (rider != -1) {
            xsArraySetInt(riders, placed, rider);
            placed = placed + 1;
        }
    }
    if (placed > 0) {
        xsArrayResizeInt(riders, placed);
        xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
        xsChatData("Wave %d is riding!", wave);
    }
}
```

---

### 731

> **They ask:** xsGetPlayerType arguments?

**Vitruvius:** `int xsGetPlayerType(int playerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetPlayerType(2) == cPlayerTypeComputer) {
        xsChatData("Player 2 has no heart.");
    }
}
```

---

### 732

> **They ask:** I found default0.xs in the xs folder. Can I write my code there?

**Vitruvius:** No. It is a temporary file, and the game may write over it at any time. Make a file with a name of your own.

---

### 733

> **They ask:** What does `strRemove` take and give back?

**Vitruvius:** `string strRemove(string str, int index, int length)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string line = strRemove("Ave amice Iuli", 4, 6);
}
```

---

### 734

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> #define cRider 448
> int wave = 0;
> int riders = -1;
>
> rule raid
>     active
>     minInterval 180
> {
>     wave += 1;
>     int placed = 0;
>     if (riders == -1) {
>         riders = xsArrayCreateInt(1, -1);
>     }
>     xsArrayResizeInt(riders, wave + 2);
>     for (int i = 0; i < wave + 2; i++) {
>         int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
>         if (rider != -1) {
>             xsArraySetInt(riders, placed, rider);
>             placed += 1;
>         }
>     }
>     if (placed > 0) {
>         xsArrayResizeInt(riders, placed);
>         xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
>         xsChatData("Wave %d is riding!", wave);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cRider = 448;
int wave = 0;
int riders = -1;

rule raid
    active
    minInterval 180
{
    wave = wave + 1;
    int placed = 0;
    if (riders == -1) {
        riders = xsArrayCreateInt(1, -1);
    }
    xsArrayResizeInt(riders, wave + 2);
    for (i = 0; < wave + 2) {
        int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
        if (rider != -1) {
            xsArraySetInt(riders, placed, rider);
            placed = placed + 1;
        }
    }
    if (placed > 0) {
        xsArrayResizeInt(riders, placed);
        xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
        xsChatData("Wave %d is riding!", wave);
    }
}
```

---

### 735

> **They ask:** I need the direction from one point to another, whatever the distance.

**Vitruvius:** With `xsVectorNormalize`. It returns a vector of length 1 that points the same way. Multiply it by as many tiles as you wish to go.

```xs
void main() {
    vector here = vector(10.0, 10.0, 0.0);
    vector there = vector(50.0, 40.0, 0.0);
    vector step = xsVectorNormalize(there - here);
}
```

---

### 736

> **They ask:** I am used to C. What does XS dislike in this script?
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
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         int count = xsGetObjectCount(p, cVillagerClass);
>         if (count > most) {
>             most = count;
>             best = p;
>         }
>     }
>     float gold = xsPlayerAttribute(best, cAttributeGold);
>     gold = gold + 1000.0;
>     xsSetPlayerAttribute(best, cAttributeGold, gold);
>     xsChatData(xsGetPlayerName(best) + " has the most villagers and is paid in gold.");
>     xsDisableSelf();
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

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

### 737

> **They ask:** How do I write a text into the file?

**Vitruvius:** With `xsWriteString`. Create the file first, or it is an error. The text takes 4 bytes for its length and then its letters.

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteString("Veni, vidi, vici");
        xsCloseFile();
    }
}
```

---

### 738

> **They ask:** How do I use &, | and << in XS?

**Vitruvius:** Not as signs. The game now has functions for it: `bitAnd`, `bitOr`, `bitXor`, `bitNot`, `bitLsh` and `bitRsh`. The signs `&&` and `||` are for true and false only.

---

### 739

> **They ask:** Signature of `xsGetHandicapMultiplier`, please.

**Vitruvius:** `float xsGetHandicapMultiplier(int playerId)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float handicap = xsGetHandicapMultiplier(1);
}
```

---

### 740

> **They ask:** Signature of `xsGetMapName`, please.

**Vitruvius:** `string xsGetMapName(bool showFileExtension)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string map = xsGetMapName(true);
    xsChatData("We fight on " + map);
}
```

---

### 741

> **They ask:** What does `xsCreateUnit` take and give back?

**Vitruvius:** `int xsCreateUnit(int objectId, int playerId, vector location, bool foundation, bool playCreatedSound, bool checkCollision)`. It gives back an `int`. `foundation` and `playCreatedSound` and `checkCollision` may be left out. For example:

```xs
void main() {
    const int cKnight = 38;
    int knight = xsCreateUnit(cKnight, 1, vector(50.0, 50.0, 0.0));
    if (knight == -1) {
        xsChatData("No room for the knight.");
    }
}
```

---

### 742

> **They ask:** What does `xsSetObjectDescription` take and give back?

**Vitruvius:** `bool xsSetObjectDescription(int playerId, int objectId, string description)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetObjectDescription(1, 38, "A rider who has seen too many winters.");
}
```

---

### 743

> **They ask:** How do I check an AI script goal of a scenario in XS?

**Vitruvius:** With `xsGetAiScriptGoal`. It answers true if the goal is set.

```xs
void main() {
    if (xsGetAiScriptGoal(2)) {
        xsChatData("The AI has reached its goal.");
    }
}
```

---

### 744

> **They ask:** string s = 5; is an error, what should it be

**Vitruvius:** Join it to an empty text: `string s = "" + 5;`.

---

### 745

> **They ask:** What does this XS show in the chat?
>
> ```xs
> void main() {
>     bool alive = true;
>     xsChatData("Alive: " + alive);
> }
> ```

**Vitruvius:** Alive: 1. XS writes true as 1 and false as 0.

---

### 746

> **They ask:** How do I get the length of an array?

**Vitruvius:** With `xsArrayGetSize`. It takes the array's number, whatever kind of things are inside.

```xs
void main() {
    int names = xsArrayCreateString(4, "nobody");
    xsChatData("There are %d places.", xsArrayGetSize(names));
}
```

---

### 747

> **They ask:** Two AIs in the same game use the same XS file. Do they share their variables?

**Vitruvius:** No. Each AI runs the code for itself, on the computer of the host, and has its own variables.

---

### 748

> **They ask:** How do I replace the z of a vector?

**Vitruvius:** With `xsVectorSetZ`. Like its two sisters it returns a new vector and leaves the old one as it was.

```xs
void main() {
    vector spot = vector(10.0, 40.0, 0.0);
    spot = xsVectorSetZ(spot, 1.0);
}
```

---

### 749

> **They ask:** How do I set a strategic number from XS?

**Vitruvius:** With `xsSetStrategicNumber`. It takes the number of the setting and its value.

```xs
void main() {
    xsSetStrategicNumber(117, 40);
}
```

---

### 750

> **They ask:** I want to lower the bonus attack against archers of a unit by 6 in XS. Which value?

**Vitruvius:** -3846, with `cAddAttribute` and `cAttack`. Build the number for 6 first and turn the sign of the whole: `(cDamageClassArchers * 256 + 6) * -1`. A minus before the 6 alone would be wrong.

---

### 751

> **They ask:** What is the inverse of tan in XS?

**Vitruvius:** With `atan`. This one. It answers in radians. For a point with an x and a y take `atan2`, which knows all four quarters.

```xs
void main() {
    float angle = atan(1.0);
}
```

---

### 752

> **They ask:** How do I cut a known beginning off a text?

**Vitruvius:** With `strRemovePrefix`. It gives the text without it, or unchanged if it does not begin so.

```xs
void main() {
    string name = strRemovePrefix("map_italia", "map_");
}
```

---

### 753

> **They ask:** I create an array inside a rule that runs every second. Is that bad?

**Vitruvius:** Never, and that is the danger: each run leaves another array behind and the memory fills. Create it once, in `main` or outside all functions, and use it again.

---

### 754

> **They ask:** How do I load a saved position?

**Vitruvius:** With `xsReadVector`. It reads 12 bytes and gives the vector.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        vector spot = xsReadVector();
        xsCloseFile();
    }
}
```

---

### 755

> **They ask:** Is it #include in XS, like in C?

**Vitruvius:** Inside an XS file write `include "tools.xs";`, with no `#` and with a semicolon at the end. `#includeXS` belongs to `.rms` files only.

---

### 756

> **They ask:** I want chat warnings at 5:00, 1:00 and 0:00 remaining.

**Vitruvius:** The rule looks once a second and compares the time that is left. Each message begins with a word, for the chat swallows a 1 at the start.

```xs
const int cEnd = 600;

rule countdown
    active
    minInterval 1
{
    int left = cEnd - xsGetGameTime();
    if (left == 300) {
        xsChatData("Five minutes remain.");
    }
    if (left == 60) {
        xsChatData("Only one minute remains!");
    }
    if (left <= 0) {
        xsChatData("The hour has struck.");
        xsDisableSelf();
    }
}
```

---

### 757

> **They ask:** How do I get the code of a letter?

**Vitruvius:** With `ord`. It gives the ASCII number, as in Python.

```xs
void main() {
    int code = ord("A");
}
```

---

### 758

> **They ask:** What does `xsArrayGetFloat` take and give back?

**Vitruvius:** `float xsArrayGetFloat(int arrayId, int index)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
    float third = xsArrayGetFloat(list, 2);
}
```

---

### 759

> **They ask:** How do I make a negative number positive?

**Vitruvius:** With `abs`. It gives the size of a number without its sign.

```xs
void main() {
    float gap = abs(12.0 - 20.0);
    xsChatData("The gap is " + gap);
}
```

---

### 760

> **They ask:** This XS loads without an error, but the numbers come out wrong. Why?
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         float angle = radians(30 * i);
>         float x = middle + 10 * cos(angle);
>         float y = middle + 10 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: whole numbers in a sum. The first number of a product decides its kind. `30 * i` with an int in front is cut to a whole number, and so is all that follows; `30.0 * i` is not. All the rest is as you wrote it.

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

### 761

> **They ask:** Does XS have += and -=?

**Vitruvius:** XS has no `+=`, `-=`, `*=` or `/=`. Write it out: `gold = gold + 100;`.

---

### 762

> **They ask:** Sort an int array in XS from small to large.

**Vitruvius:** XS has no sort of its own. This one is the simplest: it goes through the array again and again and swaps neighbours that stand wrongly. For some dozens of numbers it is quick enough.

```xs
void sortUp(int list = -1) {
    int last = xsArrayGetSize(list) - 1;
    for (round1 = 0; < last) {
        for (i = 0; < last) {
            int a = xsArrayGetInt(list, i);
            int b = xsArrayGetInt(list, i + 1);
            if (a > b) {
                xsArraySetInt(list, i, b);
                xsArraySetInt(list, i + 1, a);
            }
        }
    }
}

void main() {
    int list = xsArrayCreateInt(5, 0);
    for (i = 0; < 5) {
        xsArraySetInt(list, i, xsGetRandomNumberLH(1, 100));
    }
    sortUp(list);
    for (i = 0; < 5) {
        xsChatData("Place " + i + ": " + xsArrayGetInt(list, i));
    }
}
```

---

### 763

> **They ask:** Translate this C-like code to XS for Age of Empires II.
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
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         int count = xsGetObjectCount(p, cVillagerClass);
>         if (count > most) {
>             most = count;
>             best = p;
>         }
>     }
>     double gold = xsPlayerAttribute(best, cAttributeGold);
>     gold += 1000.0;
>     xsSetPlayerAttribute(best, cAttributeGold, gold);
>     xsChatData(xsGetPlayerName(best) + " has the most villagers and is paid in gold.");
>     xsDisableSelf();
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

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

### 764

> **They ask:** Save the highest score of my scenario into a file and read it back at the next start. XS, single player.

**Vitruvius:** The file bears the name of the scenario. Put your scenario's name into `cBook`, or it will look for another. It is for one player alone, for online every machine would have to hold the same file.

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

### 765

> **They ask:** xsBuildUnit arguments?

**Vitruvius:** `bool xsBuildUnit(int unitIds, int objectId, vector location1, vector location2, bool isShiftQueue, bool isFormationCommand)`. It gives back a `bool`. `location2` and `isShiftQueue` and `isFormationCommand` may be left out. For example:

```xs
void main() {
    int builders = xsGetPlayerUnitIds(1, cVillagerClass);
    xsBuildUnit(builders, 12, vector(48.0, 52.0, 0.0));
}
```

---

### 766

> **They ask:** Does XS have classes or structs?

**Vitruvius:** No. Keep one array for each property and use the same index in all of them. Or take the library `XsStructs` by KSneijders, which imitates structs.

---

### 767

> **They ask:** sudden death with a grace period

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

### 768

> **They ask:** XS gives an error at 5 & 3. How do I do a bitwise and?

**Vitruvius:** With `bitAnd`. The operator does not exist, but the function does.

```xs
void main() {
    int both = bitAnd(5, 3);
}
```

---

### 769

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> mutable bool isOdd(int n = 0) {
>     return false;
> }
>
> bool isEven(int n = 0) {
>     if (n == 0) {
>         return true;
>     }
>     return isOdd(n - 1);
> }
>
> bool isOdd(int n = 0) {
>     if (n == 0) {
>         return false;
>     }
>     return isEven(n - 1);
> }
>
> void main() {
>     if (isEven(10)) {
>         xsChatData("Ten is even.");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
mutable bool isOdd(int n = 0) {
    return (false);
}

bool isEven(int n = 0) {
    if (n == 0) {
        return (true);
    }
    return (isOdd(n - 1));
}

bool isOdd(int n = 0) {
    if (n == 0) {
        return (false);
    }
    return (isEven(n - 1));
}

void main() {
    if (isEven(10)) {
        xsChatData("Ten is even.");
    }
}
```

---

### 770

> **They ask:** How do I get a list of all villagers of a player?

**Vitruvius:** With `xsGetPlayerUnitIds`. It makes an array with their numbers on the map. It takes an object or a whole class. Hand it an old array as the third argument when you call it again and again, for arrays never go away.

```xs
void main() {
    int list = xsGetPlayerUnitIds(1, cVillagerClass);
    xsChatData("Villagers: " + xsArrayGetSize(list));
}
```

---

### 771

> **They ask:** Who owns this unit?

**Vitruvius:** With `xsGetUnitOwner`. It gives the number of the player.

```xs
void main() {
    xsChatData("It belongs to " + xsGetPlayerName(xsGetUnitOwner(101)));
}
```

---

### 772

> **They ask:** xsWriteFloat arguments?

**Vitruvius:** `bool xsWriteFloat(float data)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteFloat(2.75);
        xsCloseFile();
    }
}
```

---

### 773

> **They ask:** strLen arguments?

**Vitruvius:** `int strLen(string str)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int length = strLen("Vitruvius");
}
```

---

### 774

> **They ask:** Does a case in XS fall through to the next one like in C?

**Vitruvius:** No. A `switch` in XS behaves like a row of `if` and `else if`: only the fitting case runs. So no `break` is written. Put each case in braces.

---

### 775

> **They ask:** Signature of `xsVectorLength`, please.

**Vitruvius:** `float xsVectorLength(vector v)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    vector here = vector(10.0, 10.0, 0.0);
    vector there = vector(13.0, 14.0, 0.0);
    xsChatData("The way is " + xsVectorLength(there - here));
}
```

---

### 776

> **They ask:** xsChatData("t %d", a) crashes with a large number.

**Vitruvius:** `%d` breaks above 999,999,999. Join the number to the text instead: `xsChatData("t " + a);`.

---

### 777

> **They ask:** Which value has 50 * 0.5 / 2 in XS?

**Vitruvius:** 12. The first number, 50, is an int, so each step is cut to a whole number. The true value is 12.5; for that, begin with a float: `50.0 * 0.5 / 2` gives 12.500000.

---

### 778

> **They ask:** My XS array of texts is too short. Can it grow?

**Vitruvius:** With `xsArrayResizeString`. Yes. Give the number of the array and the new length.

```xs
void main() {
    int list = xsArrayCreateString(8, "");
    xsArrayResizeString(list, 16);
}
```

---

### 779

> **They ask:** How much have I written into the buffer so far?

**Vitruvius:** With `xsGetWriteNetDataPosition`. It gives the place where the next writing goes. Keep it below 256.

```xs
void main() {
    int used = xsGetWriteNetDataPosition();
}
```

---

### 780

> **They ask:** Which values does i take in `for (i = 2; <= 50)` in XS, and how often does the loop run?

**Vitruvius:** 2, 3, 4 and so on to 50: 49 times. The 50 itself is included. The step is always 1.

---

### 781

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> rule robinHood
>     active
>     minInterval 120
> {
>     int rich = 0;
>     int poor = 0;
>     double most = -1.0;
>     double least = 9999999.0;
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         double gold = xsPlayerAttribute(p, cAttributeGold);
>         if (gold > most) {
>             most = gold;
>             rich = p;
>         }
>         if (gold < least) {
>             least = gold;
>             poor = p;
>         }
>     }
>     if (rich == poor) {
>         return;
>     }
>     double share = most / 10;
>     xsSetPlayerAttribute(rich, cAttributeGold, most - share);
>     xsSetPlayerAttribute(poor, cAttributeGold, least + share);
>     xsChatData("The rich have paid " + round(share, 0) + " gold to the poor.");
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `!` for "not". Compare with `== false`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
rule robinHood
    active
    minInterval 120
{
    int rich = 0;
    int poor = 0;
    float most = -1.0;
    float least = 9999999.0;
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float gold = xsPlayerAttribute(p, cAttributeGold);
        if (gold > most) {
            most = gold;
            rich = p;
        }
        if (gold < least) {
            least = gold;
            poor = p;
        }
    }
    if (rich == poor) {
        return;
    }
    float share = most / 10;
    xsSetPlayerAttribute(rich, cAttributeGold, most - share);
    xsSetPlayerAttribute(poor, cAttributeGold, least + share);
    xsChatData("The rich have paid " + round(share, 0) + " gold to the poor.");
}
```

---

### 782

> **They ask:** How do I write a number in binary?

**Vitruvius:** With `bin`. As a text of ones and zeros. The second argument, for the case of failure, must be given.

```xs
void main() {
    int flags = bin("1010", 0);
}
```

---

### 783

> **They ask:** What does `xsGetUnitProperty` take and give back?

**Vitruvius:** `float xsGetUnitProperty(int unitId, int property, int typeOrPlayer)`. It gives back a `float`. `typeOrPlayer` may be left out. For example:

```xs
void main() {
    float locked = xsGetUnitProperty(350, cUnitLocked);
}
```

---

### 784

> **They ask:** Make an XS rule that pays every living player 50 food each minute.

**Vitruvius:** A rule with `minInterval 60` comes back every minute. The defeated get nothing.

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

### 785

> **They ask:** Can a script change a player's colour?

**Vitruvius:** With `xsSetPlayerColor`. Yes. The colours have names that begin with `cColorId`, and they count from 0, so player 1's blue is 0.

```xs
void main() {
    xsSetPlayerColor(2, cColorIdPurple);
}
```

---

### 786

> **They ask:** Signature of `xsGetRandomNumber`, please.

**Vitruvius:** `int xsGetRandomNumber()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int roll = xsGetRandomNumber() % 100;
}
```

---

### 787

> **They ask:** Signature of `pow`, please.

**Vitruvius:** `float pow(float x, float y)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float cube = pow(3.0, 3.0);
    xsChatData("The cube is " + cube);
}
```

---

### 788

> **They ask:** I read a file, and online the players fall out of sync. How do I share the number safely?

**Vitruvius:** With `xsWriteNetInt`. One machine writes the value into the buffer and sends it, and every machine then uses it in the function that is called.

```xs
void receive(int sender = 0) {
    xsSetReadNetDataPosition(0);
    int level = xsReadNetInt();
    xsChatData("Level " + level);
}

void main() {
    xsResetNetData();
    int at = xsWriteNetInt(3);
    xsSendNetData("receive");
}
```

---

### 789

> **They ask:** What does `xsUnsyncGetTimerTimeRemaining` take and give back?

**Vitruvius:** `float xsUnsyncGetTimerTimeRemaining(int timerId, int timerUnit, int playerId)`. It gives back a `float`. `timerUnit` and `playerId` may be left out. For example:

```xs
void main() {
    float left = xsUnsyncGetTimerTimeRemaining(1, cTimerUnitSeconds);
}
```

---

### 790

> **They ask:** What does `xsChatData("It is " + (9 * 5.5));` show in XS?

**Vitruvius:** 49. The first number, 9, is an int, so each step is cut to a whole number. The true value is 49.5; for that, begin with a float: `9.0 * 5.5` gives 49.500000.

---

### 791

> **They ask:** How do I count the tasks of one particular unit on the map?

**Vitruvius:** With `xsGetUnitTaskCount`. It takes the unit's own number, not that of its kind.

```xs
void main() {
    int tasks = xsGetUnitTaskCount(101);
}
```

---

### 792

> **They ask:** Why does my array give me -1?

**Vitruvius:** No crash, but a stand-in: -1 for an int, -1.0 for a float, false for a bool, an empty text for a string and a vector of zeros. If -1 turns up, check the index and whether the array was ever created.

---

### 793

> **They ask:** Which values does i take in `for (i = 5; >= 1)` in XS, and how often does the loop run?

**Vitruvius:** 5, 4, 3, 2, 1: 5 times. The 1 itself is included. The step is always 1, here downwards.

---

### 794

> **They ask:** Which arguments does xsGetTechAttribute have in XS, and in what order?

**Vitruvius:** `int xsGetTechAttribute(int playerId, int techId, int techAttribute, int indexOrCostType)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int gold = xsGetTechAttribute(1, 22, cTechCost, cAttributeGold);
    xsChatData("Loom costs " + gold + " gold.");
}
```

---

### 795

> **They ask:** In XS, what is the result of `100 / 3`?

**Vitruvius:** 33. The first number, 100, is an int, so each step is cut to a whole number. The true value is 33.3333; for that, begin with a float: `100.0 / 3` gives 33.333332.

---

### 796

> **They ask:** Which arguments does radians have in XS, and in what order?

**Vitruvius:** `float radians(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float y = sin(radians(30.0));
}
```

---

### 797

> **They ask:** Which arguments does xsGetVictoryTime have in XS, and in what order?

**Vitruvius:** `int xsGetVictoryTime()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int left = xsGetVictoryTime();
    if (left > 0) {
        xsChatData("Seconds left: " + (left / 2));
    }
}
```

---

### 798

> **They ask:** What does `xsChatData("It is " + (1.5 * 3));` show in XS?

**Vitruvius:** 4.500000. The first number, 1.5, is a float, and so is the result.

---

### 799

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> #define cHero 101
>
> rule heroHeals
>     active
>     minInterval 10
> {
>     if (xsDoesUnitExist(cHero) == false) {
>         xsDisableSelf();
>         return;
>     }
>     float full = xsGetObjectAttribute(xsGetUnitOwner(cHero), xsGetUnitObjectId(cHero), cHitpoints);
>     float health = xsGetUnitHitpoints(cHero);
>     health = health + 5.0;
>     if (health > full) {
>         health = full;
>     }
>     xsSetUnitHitpoints(cHero, health);
> }
> ```

**Vitruvius:** This is a habit of other languages: the constants. XS has no `#define`. A constant is written `const int cKnight = 38;`. All the rest is as you wrote it.

```xs
const int cHero = 101;

rule heroHeals
    active
    minInterval 10
{
    if (xsDoesUnitExist(cHero) == false) {
        xsDisableSelf();
        return;
    }
    float full = xsGetObjectAttribute(xsGetUnitOwner(cHero), xsGetUnitObjectId(cHero), cHitpoints);
    float health = xsGetUnitHitpoints(cHero);
    health = health + 5.0;
    if (health > full) {
        health = full;
    }
    xsSetUnitHitpoints(cHero, health);
}
```

---

### 800

> **They ask:** What does `xsGetDifficulty` take and give back?

**Vitruvius:** `int xsGetDifficulty()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsGetDifficulty() >= cDifficultyEasy) {
        xsSetPlayerAttribute(1, cAttributeGold, 1000);
    }
}
```

---

### 801

> **They ask:** Signature of `xsGetWorldTime`, please.

**Vitruvius:** `int xsGetWorldTime()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int now = xsGetWorldTime();
}
```

---

### 802

> **They ask:** What does plain xsGetRandomNumber give?

**Vitruvius:** With `xsGetRandomNumber`. A number between 0 and 32767. For a range of your own take `xsGetRandomNumberLH`.

```xs
void main() {
    int roll = xsGetRandomNumber() % 100;
}
```

---

### 803

> **They ask:** What does `xsVectorSet` take and give back?

**Vitruvius:** `vector xsVectorSet(float x, float y, float z)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    float x = 30.0;
    float y = 45.5;
    vector spot = xsVectorSet(x, y + 2.0, 0.0);
}
```

---

### 804

> **They ask:** How do I send villagers to build a barracks?

**Vitruvius:** With `xsBuildUnit`. It takes an array of builders, the building and the place. The place must be seen, the building available, and the player pays. For a wall a second place tells where it ends.

```xs
void main() {
    int builders = xsGetPlayerUnitIds(1, cVillagerClass);
    xsBuildUnit(builders, 12, vector(48.0, 52.0, 0.0));
}
```

---

### 805

> **They ask:** Which arguments does xsGetVictoryPlayer have in XS, and in what order?

**Vitruvius:** `int xsGetVictoryPlayer()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int leader = xsGetVictoryPlayer();
}
```

---

### 806

> **They ask:** How do I read a float from a text?

**Vitruvius:** With `strToFloat`. It gives the number, or the second argument if the text is none.

```xs
void main() {
    float speed = strToFloat("1.35", 0.0);
}
```

---

### 807

> **They ask:** Which number do I give xsEffectAmount to set melee attack to 12?

**Vitruvius:** 1036: the class times 256 plus the value, 4 × 256 + 12. In the script it reads better as `cDamageClassMelee * 256 + 12`, with the attribute `cAttack`.

---

### 808

> **They ask:** This is half C# and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> int largest(int list) {
>     int best = list[0];
>     for (int i = 1; i < xsArrayGetSize(list); i++) {
>         int value = list[i];
>         if (value > best) {
>             best = value;
>         }
>     }
>     return best;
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

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.

The whole script, mended:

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

### 809

> **They ask:** kills as a percentage in the chat

**Vitruvius:** It counts all kills first. The division begins with a float, or every share would be 0, and the word percent stands in place of the sign, which crashes the chat.

```xs
void showShares() {
    float total = 0.0;
    for (p = 1; <= xsGetNumPlayers()) {
        total = total + xsPlayerAttribute(p, cAttributeKills);
    }
    if (total == 0.0) {
        xsChatData("No blood has been shed yet.");
        return;
    }
    for (p = 1; <= xsGetNumPlayers()) {
        float share = 100.0 * xsPlayerAttribute(p, cAttributeKills) / total;
        xsChatData(xsGetPlayerName(p) + " has " + round(share, 1) + " percent of the kills.");
    }
}
```

---

### 810

> **They ask:** Which arguments does ln have in XS, and in what order?

**Vitruvius:** `float ln(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float a = ln(10.0);
}
```

---

### 811

> **They ask:** Which arguments does atan have in XS, and in what order?

**Vitruvius:** `float atan(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = atan(1.0);
}
```

---

### 812

> **They ask:** This is half C# and half XS. Make it all XS, and tell me what you changed.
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
>         } else if (xsArrayGetInt(since, p) == -1) {
>             xsArraySetInt(since, p, now);
>             xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
>         } else if (now - xsArrayGetInt(since, p) >= 180) {
>             xsDeclareVictory(p, false);
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `!` for "not". Compare with `== false`.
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

### 813

> **They ask:** xsSetRulePriority arguments?

**Vitruvius:** `void xsSetRulePriority(string ruleName, int rulePriority)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetRulePriority("taxes", 90);
}
```

---

### 814

> **They ask:** How do I put something into the middle of a text?

**Vitruvius:** With `strInsert`. The text, the place, the piece.

```xs
void main() {
    string line = strInsert("Ave Iuli", 4, "amice ");
}
```

---

### 815

> **They ask:** Which arguments does xsInitiateResearch have in XS, and in what order?

**Vitruvius:** `bool xsInitiateResearch(int buildingId, int techId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int centers = xsGetPlayerUnitIds(1, 109);
    if (xsArrayGetSize(centers) > 0) {
        xsInitiateResearch(xsArrayGetInt(centers, 0), 22);
    }
}
```

---

### 816

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> int found = -1;
>
> int near(int player = 1, int family = 906, vector spot = cInvalidVector, double reach = 8.0) {
>     int count = 0;
>     xsGetPlayerUnitIds(player, family, found);
>     for (int i = 0; i < xsArrayGetSize(found); i++) {
>         vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
>         if (dist(here, spot) <= reach) {
>             count = count + 1;
>         }
>     }
>     return count;
> }
>
> rule holdTheHill
>     active
>     minInterval 5
> {
>     if (found == -1) {
>         found = xsArrayCreateInt(1, -1);
>     }
>     double middle = 0.5 * xsGetMapWidth();
>     vector hill = vector(middle, middle, 0.0);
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
>         double gold = xsPlayerAttribute(best, cAttributeGold);
>         gold = gold + 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- What `return` gives back must stand in round brackets.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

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

### 817

> **They ask:** How do I sort two names by the alphabet?

**Vitruvius:** Yes. `==` and `!=` compare texts, and `<` tells whether the first comes earlier in the alphabet. No `strcmp` is needed.

---

### 818

> **They ask:** Write an XS countdown of ten minutes that warns at five minutes, at one minute and at the end.

**Vitruvius:** The rule looks once a second and compares the time that is left. Each message begins with a word, for the chat swallows a 1 at the start.

```xs
const int cEnd = 600;

rule countdown
    active
    minInterval 1
{
    int left = cEnd - xsGetGameTime();
    if (left == 300) {
        xsChatData("Five minutes remain.");
    }
    if (left == 60) {
        xsChatData("Only one minute remains!");
    }
    if (left <= 0) {
        xsChatData("The hour has struck.");
        xsDisableSelf();
    }
}
```

---

### 819

> **They ask:** Signature of `xsGetTechName`, please.

**Vitruvius:** `string xsGetTechName(int techId, int playerId, bool internalName)`. It gives back a `string`. `internalName` may be left out. For example:

```xs
void main() {
    xsChatData("Next comes " + xsGetTechName(22, 1));
}
```

---

### 820

> **They ask:** How do I count the houses of a player?

**Vitruvius:** With `xsGetObjectCount`. It counts those that stand, or live. Foundations and what is still in training count only in `xsGetObjectCountTotal`.

```xs
void main() {
    xsChatData("Houses: " + xsGetObjectCount(1, 70));
}
```

---

### 821

> **They ask:** xsPlaySound arguments?

**Vitruvius:** `bool xsPlaySound(string eventOrSoundFileName, int playerId, vector position, float angle, int unitId, bool global)`. It gives back a `bool`. `playerId` and `position` and `angle` and `unitId` and `global` may be left out. For example:

```xs
void main() {
    xsPlaySound("horn", -1);
}
```

---

### 822

> **They ask:** xsGetUnitHitpoints arguments?

**Vitruvius:** `float xsGetUnitHitpoints(int unitId)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float health = xsGetUnitHitpoints(101);
}
```

---

### 823

> **They ask:** How far is a building under construction?

**Vitruvius:** With `xsGetUnitBuildPoints`. It gives the build points that the foundation has by now.

```xs
void main() {
    float points = xsGetUnitBuildPoints(350);
}
```

---

### 824

> **They ask:** I want a rule to run a single time and then never again.

**Vitruvius:** With `xsDisableSelf`. Call it as the last line of the rule. It works only inside a rule, and the rule sleeps until somebody enables it again.

```xs
rule sentry
    active
    minInterval 30
{
    xsChatData("The gates are open.");
    xsDisableSelf();
}
```

---

### 825

> **They ask:** How do I give a player 500 wood?

**Vitruvius:** With `xsSetPlayerAttribute`. It sets the amount, it does not add. So read what he has and write the sum.

```xs
void main() {
    float wood = xsPlayerAttribute(1, cAttributeWood);
    xsSetPlayerAttribute(1, cAttributeWood, wood + 500);
}
```

---

### 826

> **They ask:** Which values does i take in `for (i = 7; >= 0)` in XS, and how often does the loop run?

**Vitruvius:** 7, 6, 5, 4, 3, 2, 1, 0: 8 times. The 0 itself is included. The step is always 1, here downwards.

---

### 827

> **They ask:** xsGetString arguments?

**Vitruvius:** `string xsGetString(int stringId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    string text = xsGetString(5083);
}
```

---

### 828

> **They ask:** Which arguments does strToUpper have in XS, and in what order?

**Vitruvius:** `string strToUpper(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string loud = strToUpper("victoria");
}
```

---

### 829

> **They ask:** xsGetNumPlayers arguments?

**Vitruvius:** `int xsGetNumPlayers()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int players = xsGetNumPlayers();
}
```

---

### 830

> **They ask:** Which arguments does xsGetObjectCopyId have in XS, and in what order?

**Vitruvius:** `int xsGetObjectCopyId(int playerId, int objectId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int copy = xsGetObjectCopyId(1, 38);
}
```

---

### 831

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> const int cHero = 101;
>
> rule heroHeals
>     active
>     minInterval 10
> {
>     if (xsDoesUnitExist(cHero) == false) {
>         xsDisableSelf();
>         return;
>     }
>     float full = xsGetObjectAttribute(xsGetUnitOwner(cHero), xsGetUnitObjectId(cHero), cHitpoints);
>     float health = xsGetUnitHitpoints(cHero);
>     health += 5.0;
>     if (health > full) {
>         health = full;
>     }
>     xsSetUnitHitpoints(cHero, health);
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
const int cHero = 101;

rule heroHeals
    active
    minInterval 10
{
    if (xsDoesUnitExist(cHero) == false) {
        xsDisableSelf();
        return;
    }
    float full = xsGetObjectAttribute(xsGetUnitOwner(cHero), xsGetUnitObjectId(cHero), cHitpoints);
    float health = xsGetUnitHitpoints(cHero);
    health = health + 5.0;
    if (health > full) {
        health = full;
    }
    xsSetUnitHitpoints(cHero, health);
}
```

---

### 832

> **They ask:** How do I read a field of a task?

**Vitruvius:** With `xsGetTaskAmount`. Fetch the task first, then ask for the field.

```xs
void main() {
    if (xsObjectTaskAmount(125, 1, 0)) {
        float range = xsGetTaskAmount(cTaskAttrWorkRange);
        xsChatData("Range: " + range);
    }
}
```

---

### 833

> **They ask:** How do I search a text from behind?

**Vitruvius:** With `strLastIndexOf`. It gives the last place where the piece stands, or -1.

```xs
void main() {
    int at = strLastIndexOf("a/b/c", "/");
}
```

---

[Next page](xs_guide_v1_07.md)
