# The language XS: its functions, its laws, and the false friends from C, page 1 of 7

### 1

> **They ask:** Which function writes a whole number into the file?

**Vitruvius:** With `xsWriteInt`. This one. Each int takes 4 bytes.

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteInt(1453);
        xsCloseFile();
    }
}
```

---

### 2

> **They ask:** Why does int b = -a; not work in XS?

**Vitruvius:** XS knows the minus only in front of a plain number, as in `-5`, not in front of a variable. Write `0 - a`, or `a * -1`.

---

### 3

> **They ask:** What does `acos` take and give back?

**Vitruvius:** `float acos(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = acos(0.5);
    xsChatData("The angle is " + degrees(angle));
}
```

---

### 4

> **They ask:** I add the same aura for cavalry and for infantry with xsTask and only the last works.

**Vitruvius:** `xsTask` does not look at the class when it compares tasks, so the second call overwrites the first. Use `xsModifyObjectTasks`, which puts each task at a place of its own.

---

### 5

> **They ask:** I want growing attack waves against player 1 from player 2, made with XS.

**Vitruvius:** Each wave gets one more rider than the last. They appear in the corner, and those that found a place are sent off together. Change the corner and the target to your own tiles.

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

### 6

> **They ask:** Can XS tell me the name of an object attribute?

**Vitruvius:** With `xsGetObjectAttributeName`. Yes, as text, from its number.

```xs
void main() {
    string name = xsGetObjectAttributeName(cHitpoints);
}
```

---

### 7

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     double middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         double angle = radians(30.0 * i);
>         double x = middle + 10.0 * cos(angle);
>         double y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the types. There is no `double`; the kind is called `float`. All the rest is as you wrote it.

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

### 8

> **They ask:** Does ++i work in XS?

**Vitruvius:** No, only `i++` and `i--`, with the signs behind the name.

---

### 9

> **They ask:** Two XS functions that call each other: how do I write that, when each must be above the other?

**Vitruvius:** Announce the second as `mutable` with a body that only holds the place, and give the real one below. Both must have the same type and the same parameters.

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

### 10

> **They ask:** Can I change how much gold is left in a mine?

**Vitruvius:** With `xsSetUnitAttributeHeld`. Yes. What a mine or a villager holds is set here.

```xs
void main() {
    xsSetUnitAttributeHeld(101, 800.0);
}
```

---

### 11

> **They ask:** What does `xsWriteString` take and give back?

**Vitruvius:** `bool xsWriteString(string data)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteString("Veni, vidi, vici");
        xsCloseFile();
    }
}
```

---

### 12

> **They ask:** count = 5; gives an error at the first use of count.

**Vitruvius:** A new variable needs its type once, when it is made: `int count = 5;`. After that write only `count = 6;`. The counter of a `for` is the one exception.

---

### 13

> **They ask:** Signature of `xsDisableSelf`, please.

**Vitruvius:** `void xsDisableSelf()`. It gives nothing back. It takes nothing. For example:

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

### 14

> **They ask:** Can a parameter be const in XS?

**Vitruvius:** No, `void f(const int a = 1)` is refused. Leave `const` away.

---

### 15

> **They ask:** What does `xsGetReadNetDataPosition` take and give back?

**Vitruvius:** `int xsGetReadNetDataPosition()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int at = xsGetReadNetDataPosition();
}
```

---

### 16

> **They ask:** How do I tell which civilization somebody plays?

**Vitruvius:** With `xsGetPlayerCivilization`. It gives the number of the civilization. Compare it with the names in XS, such as `cFranks`.

```xs
void main() {
    if (xsGetPlayerCivilization(1) == cFranks) {
        xsChatData("Vive la France!");
    }
}
```

---

### 17

> **They ask:** What does `xsSetRulePrioritySelf` take and give back?

**Vitruvius:** `void xsSetRulePrioritySelf(int rulePriority)`. It gives nothing back. Every argument must be given. For example:

```xs
rule sentry
    active
    minInterval 30
{
    xsSetRulePrioritySelf(10);
}
```

---

### 18

> **They ask:** xsDoesUnitExist arguments?

**Vitruvius:** `bool xsDoesUnitExist(int unitId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int hero = 101;
    if (xsDoesUnitExist(hero) == false) {
        xsChatData("The hero has fallen.");
    }
}
```

---

### 19

> **They ask:** The game crashes when my trigger researches Loom a second time.

**Vitruvius:** `xsResearchTechnology` must not be called twice for the same technology and player. Ask first: research only if `xsGetTechState(tech, player) != cTechStateDone`.

---

### 20

> **They ask:** Signature of `xsArrayResizeVector`, please.

**Vitruvius:** `bool xsArrayResizeVector(int arrayId, int newSize)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
    xsArrayResizeVector(list, 16);
}
```

---

### 21

> **They ask:** What does `xsTaskAmount` take and give back?

**Vitruvius:** `void xsTaskAmount(int taskFieldId, float value)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsResetTaskAmount();
    xsTaskAmount(cTaskAttrWorkValue1, 2.0);
    xsTaskAmount(cTaskAttrWorkRange, 5.0);
}
```

---

### 22

> **They ask:** What does `xsSetRuleMaxIntervalSelf` take and give back?

**Vitruvius:** `void xsSetRuleMaxIntervalSelf(int interval)`. It gives nothing back. Every argument must be given. For example:

```xs
rule sentry
    active
    minInterval 30
{
    xsSetRuleMaxIntervalSelf(40);
}
```

---

### 23

> **They ask:** How do I make an array of positions in XS?

**Vitruvius:** With `xsArrayCreateVector`. Give its length and the value that fills it at first. You get back the number of the array, always an `int`, whatever is inside. Make it once and not in a rule, for arrays never go away.

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
}
```

---

### 24

> **They ask:** Which arguments does xsSetTriggerVariable have in XS, and in what order?

**Vitruvius:** `void xsSetTriggerVariable(int variableId, int value)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetTriggerVariable(0, 5);
}
```

---

### 25

> **They ask:** random order of 8 players without doubles, xs

**Vitruvius:** It fills an array with 1 to 8 and then swaps each place with a random one before it or itself. So every number stays in it exactly once.

```xs
int shuffled() {
    int list = xsArrayCreateInt(8, 0);
    for (i = 0; < 8) {
        xsArraySetInt(list, i, i + 1);
    }
    for (i = 7; > 0) {
        int j = xsGetRandomNumberLH(0, i + 1);
        int kept = xsArrayGetInt(list, i);
        xsArraySetInt(list, i, xsArrayGetInt(list, j));
        xsArraySetInt(list, j, kept);
    }
    return (list);
}

void main() {
    int order = shuffled();
    for (i = 0; < 8) {
        xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
    }
}
```

---

### 26

> **They ask:** min max clamp functions xs

**Vitruvius:** XS has none of the three, so here they are, with a `main` that tries them. To share them, put the first three into `tools.xs` and write `include "tools.xs";` at the top of the other file.

```xs
int least(int a = 0, int b = 0) {
    if (a < b) {
        return (a);
    }
    return (b);
}

int most(int a = 0, int b = 0) {
    if (a > b) {
        return (a);
    }
    return (b);
}

int clamp(int value = 0, int low = 0, int high = 0) {
    return (least(most(value, low), high));
}

void main() {
    xsChatData("Clamped: " + clamp(140, 0, 100));
}
```

---

### 27

> **They ask:** My scenario does not find myscript.xs. I wrote "myscript.xs" in the Script Filename field.

**Vitruvius:** Write the name without its ending: `myscript`, in the field `Script Filename` under the `Map` tab.

---

### 28

> **They ask:** What does `xsRemoveUnit` take and give back?

**Vitruvius:** `bool xsRemoveUnit(int unitId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsDoesUnitExist(101)) {
        xsRemoveUnit(101);
    }
}
```

---

### 29

> **They ask:** What does `xsUnsyncIsUnitVisible` take and give back?

**Vitruvius:** `bool xsUnsyncIsUnitVisible(int unitId, bool allowInFog, int playerId)`. It gives back a `bool`. `allowInFog` and `playerId` may be left out. For example:

```xs
void main() {
    if (xsUnsyncIsUnitVisible(101)) {
        xsChatData("There they are!");
    }
}
```

---

### 30

> **They ask:** xsSendChat arguments?

**Vitruvius:** `bool xsSendChat(string msg, int playerId, bool silent)`. It gives back a `bool`. `playerId` and `silent` may be left out. For example:

```xs
void main() {
    xsSendChat("Only you may read this.", 1);
}
```

---

### 31

> **They ask:** Give me XS that changes the knight: speed x1.1, hp -20, for everyone.

**Vitruvius:** Without a player at the end `xsEffectAmount` holds for everyone but Gaia. The speed is multiplied, the hitpoints are added to, with a negative number.

```xs
const int cKnight = 38;

void main() {
    xsEffectAmount(cMulAttribute, cKnight, cMovementSpeed, 1.1);
    xsEffectAmount(cAddAttribute, cKnight, cHitpoints, -20);
}
```

---

### 32

> **They ask:** Which arguments does xsDisplayTimer have in XS, and in what order?

**Vitruvius:** `bool xsDisplayTimer(int timerId, string msg, int time, int timerUnit, bool resetTimer, int playerId)`. It gives back a `bool`. `timerUnit` and `resetTimer` and `playerId` may be left out. For example:

```xs
void main() {
    xsDisplayTimer(1, "The siege begins in <TIMER>", 300);
}
```

---

### 33

> **They ask:** How do I turn the text "25" into a number?

**Vitruvius:** With `strToInt`. It reads the text as an int. The second argument is the base, commonly 10, and the third is what you get if it is no number.

```xs
void main() {
    int amount = strToInt("25", 10, 0);
}
```

---

### 34

> **They ask:** Can I call spawn(3) from a Script Call effect?

**Vitruvius:** A Script Call can only call functions without parameters. One with arguments stops all XS in silence, without an error. Write a small function with no parameters that calls yours with the numbers you want.

---

### 35

> **They ask:** How do I give a unit to another player?

**Vitruvius:** With `xsSetUnitOwner`. Name the unit and its new lord. With false at the end it does not flash.

```xs
void main() {
    xsSetUnitOwner(101, 2);
}
```

---

### 36

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> void main() {
>     for (p = 1; <= xsGetNumPlayers()) {
>         float gold = xsPlayerAttribute(p, cAttributeGold);
>         gold += 200.0;
>         xsSetPlayerAttribute(p, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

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

### 37

> **They ask:** What does `xsGetUnitPlayerName` take and give back?

**Vitruvius:** `string xsGetUnitPlayerName(int unitId)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string lord = xsGetUnitPlayerName(101);
}
```

---

### 38

> **They ask:** Can I overwrite something in the network buffer?

**Vitruvius:** With `xsSetWriteNetDataPosition`. Set the place of writing back to it, then write.

```xs
void main() {
    xsSetWriteNetDataPosition(0);
}
```

---

### 39

> **They ask:** In which order do my rules run?

**Vitruvius:** From the highest `priority` to the lowest.

---

### 40

> **They ask:** Which arguments does xsReadFloat have in XS, and in what order?

**Vitruvius:** `float xsReadFloat()`. It gives back a `float`. It takes nothing. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        float speed = xsReadFloat();
        xsCloseFile();
    }
}
```

---

### 41

> **They ask:** is there a linter for xs

**Vitruvius:** Yes: `xs-check` by Alian713 reads your file and names errors and the usual traps with their lines. It catches much, but it does not play: test in a scenario afterwards.

---

### 42

> **They ask:** why does this xs not load
>
> ```xs
> const int cLoom = 22;
>
> rule freeLoom
>     active
>     minInterval 10
> {
>     if (xsGetGameTime() < 300) {
>         return;
>     }
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (xsGetPlayerInGame(p) && (xsGetTechState(cLoom, p) != cTechStateDone)) {
>             xsResearchTechnology(cLoom, true, false, p);
>         }
>     }
>     xsDisableSelf();
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
const int cLoom = 22;

rule freeLoom
    active
    minInterval 10
{
    if (xsGetGameTime() < 300) {
        return;
    }
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) && (xsGetTechState(cLoom, p) != cTechStateDone)) {
            xsResearchTechnology(cLoom, true, false, p);
        }
    }
    xsDisableSelf();
}
```

---

### 43

> **They ask:** How do I tell people from computer players?

**Vitruvius:** With `xsGetPlayerType`. Compare its answer with `cPlayerTypeHuman` and `cPlayerTypeComputer`.

```xs
void main() {
    if (xsGetPlayerType(2) == cPlayerTypeComputer) {
        xsChatData("Player 2 has no heart.");
    }
}
```

---

### 44

> **They ask:** Which arguments does xsOpenFile have in XS, and in what order?

**Vitruvius:** `bool xsOpenFile(string filename)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        int level = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 45

> **They ask:** How do I skip players who are already defeated?

**Vitruvius:** With `xsGetPlayerInGame`. It answers true while the player still lives.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p)) {
            xsChatData(xsGetPlayerName(p) + " still stands.");
        }
    }
}
```

---

### 46

> **They ask:** How do I read a whole number out of the network buffer?

**Vitruvius:** With `xsReadNetInt`. It reads the next value as an int.

```xs
void receive(int sender = 0) {
    int value = xsReadNetInt();
}

void main() {
    xsSendNetData("receive");
}
```

---

### 47

> **They ask:** How do I jump to a certain place in the file?

**Vitruvius:** With `xsSetFilePosition`. It takes the byte, counted from 0. The third int of a file of ints begins at 8.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        xsSetFilePosition(8);
        int third = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 48

> **They ask:** xsSetUnitCharge arguments?

**Vitruvius:** `bool xsSetUnitCharge(int unitId, float value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetUnitCharge(101, 25.0);
}
```

---

### 49

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> int closest(int player, int family, vector spot) {
>     int list = xsGetPlayerUnitIds(player, family);
>     int best = -1;
>     float least = 9999.0;
>     for (i = 0; < xsArrayGetSize(list)) {
>         int unit = xsArrayGetInt(list, i);
>         float way = dist(xsGetUnitPosition(unit), spot);
>         if (way < least) {
>             least = way;
>             best = unit;
>         }
>     }
>     return (best);
> }
>
> void main() {
>     int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
>     if (found != -1) {
>         xsSetUnitCaption(found, "Nearest");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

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

### 50

> **They ask:** How do I write a text above a unit's head?

**Vitruvius:** With `xsSetUnitCaption`. It sets the caption of that one unit.

```xs
void main() {
    xsSetUnitCaption(101, "Spartacus");
}
```

---

### 51

> **They ask:** How do I heal a unit by script?

**Vitruvius:** With `xsSetUnitHitpoints`. It sets the hitpoints of one unit. Read the full number of its kind, and you heal it wholly.

```xs
void main() {
    int kind = xsGetUnitObjectId(101);
    int owner = xsGetUnitOwner(101);
    xsSetUnitHitpoints(101, xsGetObjectAttribute(owner, kind, cHitpoints));
}
```

---

### 52

> **They ask:** Which arguments does xsGetLocale have in XS, and in what order?

**Vitruvius:** `int xsGetLocale()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsGetLocale() == cLocaleItalian) {
        xsChatData("Salve!");
    }
}
```

---

### 53

> **They ask:** fibonacci in age of empires xs

**Vitruvius:** Two numbers are carried along, and their sum becomes the next.

```xs
void main() {
    int a = 0;
    int b = 1;
    while (a < 1000) {
        xsChatData("Fibonacci: " + a);
        int next = a + b;
        a = b;
        b = next;
    }
}
```

---

### 54

> **They ask:** How do I make an array in XS? int a[5]; does not work.

**Vitruvius:** XS has no square brackets. `xsArrayCreateInt(5, 0)` makes an array and gives you its number. You keep that number in an `int` and use it with `xsArrayGetInt(list, i)` and `xsArraySetInt(list, i, value)`. Places count from 0.

---

### 55

> **They ask:** I want a rule that grows faster with every run.

**Vitruvius:** With `xsSetRuleMinIntervalSelf`. The rule sets its own pause here. Keep the number in a global variable and lower it each time, but never to nothing.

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

### 56

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> mutable bool isOdd(int n) {
>     return (false);
> }
>
> bool isEven(int n) {
>     if (n == 0) {
>         return (true);
>     }
>     return (isOdd(n - 1));
> }
>
> bool isOdd(int n) {
>     if (n == 0) {
>         return (false);
>     }
>     return (isEven(n - 1));
> }
>
> void main() {
>     if (isEven(10)) {
>         xsChatData("Ten is even.");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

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

### 57

> **They ask:** Is a || b && c the same in XS as in C?

**Vitruvius:** No. In C the `&&` goes first. XS reads from left to right, so `a || b && c` means `(a || b) && c`. Always write the brackets.

---

### 58

> **They ask:** Should I use cAttrMulGoldCost to raise a tech's price step by step?

**Vitruvius:** Better not. Adding and multiplying start sometimes from the present price and sometimes from the first. Keep the price in a variable of your own and write it with `cAttrSetGoldCost`.

---

### 59

> **They ask:** How do I turn radians into degrees?

**Vitruvius:** With `degrees`. This is the way back from `radians`.

```xs
void main() {
    float angle = degrees(3.14159);
}
```

---

### 60

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> int shuffled() {
>     int list = xsArrayCreateInt(8, 0);
>     for (int i = 0; i < 8; i++) {
>         xsArraySetInt(list, i, i + 1);
>     }
>     for (int i = 7; i > 0; i--) {
>         int j = xsGetRandomNumberLH(0, i + 1);
>         int kept = list[i];
>         xsArraySetInt(list, i, xsArrayGetInt(list, j));
>         xsArraySetInt(list, j, kept);
>     }
>     return list;
> }
>
> void main() {
>     int order = shuffled();
>     for (int i = 0; i < 8; i++) {
>         xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- What `return` gives back must stand in round brackets.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.

The whole script, mended:

```xs
int shuffled() {
    int list = xsArrayCreateInt(8, 0);
    for (i = 0; < 8) {
        xsArraySetInt(list, i, i + 1);
    }
    for (i = 7; > 0) {
        int j = xsGetRandomNumberLH(0, i + 1);
        int kept = xsArrayGetInt(list, i);
        xsArraySetInt(list, i, xsArrayGetInt(list, j));
        xsArraySetInt(list, j, kept);
    }
    return (list);
}

void main() {
    int order = shuffled();
    for (i = 0; < 8) {
        xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
    }
}
```

---

### 61

> **They ask:** Which arguments does xsEnableRuleGroup have in XS, and in what order?

**Vitruvius:** `void xsEnableRuleGroup(string ruleGroupName)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsEnableRuleGroup("finale");
}
```

---

### 62

> **They ask:** In XS, what is the result of `8 * 0.25`?

**Vitruvius:** 2. The first number, 8, is an int, so each step is cut to a whole number.

---

### 63

> **They ask:** How do I get the time of the game in seconds?

**Vitruvius:** With `xsGetGameTime`. It counts the seconds of the game.

```xs
void main() {
    int minutes = xsGetGameTime() / 60;
    xsChatData("Minutes played: " + minutes);
}
```

---

### 64

> **They ask:** How do I turn a float into an int in XS?

**Vitruvius:** Simply assign it: `int whole = 3.9;` gives 3. It is cut off, not rounded. To round first, use `round(x, 0)`, and to go up, `xsCeilToInt(x)`.

---

### 65

> **They ask:** Can I check an XS script without starting the game?

**Vitruvius:** Yes: `xs-check` by Alian713 reads your file and names errors and the usual traps with their lines. It catches much, but it does not play: test in a scenario afterwards.

---

### 66

> **They ask:** Which arguments does xsWriteNetFloat have in XS, and in what order?

**Vitruvius:** `int xsWriteNetFloat(float value)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    xsResetNetData();
    int at = xsWriteNetFloat(1.5);
}
```

---

### 67

> **They ask:** Which value has 12.0 / 5 + 0.5 in XS?

**Vitruvius:** 2.900000. The first number, 12.0, is a float, and so is the result.

---

### 68

> **They ask:** Which arguments does xsGetPlayerUnitIds have in XS, and in what order?

**Vitruvius:** `int xsGetPlayerUnitIds(int playerId, int objectOrClassId, int arrayId)`. It gives back an `int`. `arrayId` may be left out. For example:

```xs
void main() {
    int list = xsGetPlayerUnitIds(1, cVillagerClass);
    xsChatData("Villagers: " + xsArrayGetSize(list));
}
```

---

### 69

> **They ask:** What does this XS show in the chat?
>
> ```xs
> void knock() {
>     static int count = 0;
>     count = count + 1;
>     xsChatData("Count " + count);
> }
>
> void main() {
>     knock();
>     knock();
>     knock();
> }
> ```

**Vitruvius:** Count 1, Count 2, Count 3. A `static` variable gets its 0 only at the first call and then keeps its value.

---

### 70

> **They ask:** 4 gaia spearmen at the corners around 80 80

**Vitruvius:** Two small loops, each over -1 and 1, give the four corners.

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

### 71

> **They ask:** Who holds the monument when King of the Hill is only the second game mode?

**Vitruvius:** With `xsGetVictoryPlayerForSecondaryGameMode`. It gives the owner. Without a second mode it gives 1, so check the mode first.

```xs
void main() {
    int holder = xsGetVictoryPlayerForSecondaryGameMode();
}
```

---

### 72

> **They ask:** In XS, what is the result of `15 / 2 * 2`?

**Vitruvius:** 14. The first number, 15, is an int, so each step is cut to a whole number. The true value is 15; for that, begin with a float: `15.0 / 2 * 2` gives 15.000000.

---

### 73

> **They ask:** What does `xsGetGarrisonedUnitIds` take and give back?

**Vitruvius:** `int xsGetGarrisonedUnitIds(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int inside = xsGetGarrisonedUnitIds(350);
    xsChatData("Within the walls: " + xsArrayGetSize(inside));
}
```

---

### 74

> **They ask:** What does this XS show in the chat?
>
> ```xs
> void main() {
>     vector spot = vector(3.0, 4.0, 0.0);
>     xsVectorSetX(spot, 30.0);
>     xsChatData("Length " + xsVectorLength(spot));
> }
> ```

**Vitruvius:** Length 5.000000. `xsVectorSetX` gives back a new vector and leaves `spot` alone, and nobody caught the new one. To change it write `spot = xsVectorSetX(spot, 30.0);`.

---

### 75

> **They ask:** How do I remove the spaces around a text?

**Vitruvius:** With `strTrim`. It cuts them off at both ends.

```xs
void main() {
    string clean = strTrim("  Roma  ");
}
```

---

### 76

> **They ask:** Which arguments does xsFlashUnit have in XS, and in what order?

**Vitruvius:** `bool xsFlashUnit(int unitId, int playerId, int soundName)`. It gives back a `bool`. `playerId` and `soundName` may be left out. For example:

```xs
void main() {
    xsFlashUnit(101, 1);
}
```

---

### 77

> **They ask:** What does `xsGetDataTypeSize` take and give back?

**Vitruvius:** `int xsGetDataTypeSize(int type)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int size = xsGetDataTypeSize(cOffsetVector);
}
```

---

### 78

> **They ask:** How do I get an angle back from its sine?

**Vitruvius:** With `asin`. It is the inverse of `sin`, and the answer is in radians.

```xs
void main() {
    float angle = asin(0.5);
    xsChatData("The angle is " + degrees(angle));
}
```

---

### 79

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> int least(int a, int b) {
>     if (a < b) {
>         return a;
>     }
>     return b;
> }
>
> int most(int a, int b) {
>     if (a > b) {
>         return a;
>     }
>     return b;
> }
>
> int clamp(int value, int low, int high) {
>     return least(most(value, low), high);
> }
>
> void main() {
>     xsChatData("Clamped: " + clamp(140, 0, 100));
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.

The whole script, mended:

```xs
int least(int a = 0, int b = 0) {
    if (a < b) {
        return (a);
    }
    return (b);
}

int most(int a = 0, int b = 0) {
    if (a > b) {
        return (a);
    }
    return (b);
}

int clamp(int value = 0, int low = 0, int high = 0) {
    return (least(most(value, low), high));
}

void main() {
    xsChatData("Clamped: " + clamp(140, 0, 100));
}
```

---

### 80

> **They ask:** How do I send a chat message to only one player?

**Vitruvius:** With `xsSendChat`. `xsChatData` speaks to all. This takes a player as its second argument.

```xs
void main() {
    xsSendChat("Only you may read this.", 1);
}
```

---

### 81

> **They ask:** What does `strToInt` take and give back?

**Vitruvius:** `int strToInt(string str, int base, int defaultValue)`. It gives back an `int`. `base` and `defaultValue` may be left out. For example:

```xs
void main() {
    int amount = strToInt("25", 10, 0);
}
```

---

### 82

> **They ask:** How do I make houses cost stone instead of wood?

**Vitruvius:** Multiply the wood cost by -2 to take it off, multiply the stone cost by -1 to open it, then set the stone cost.

---

### 83

> **They ask:** xsObjectTaskAmount arguments?

**Vitruvius:** `bool xsObjectTaskAmount(int objectId, int playerId, int taskId)`. It gives back a `bool`. Every argument must be given. For example:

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

### 84

> **They ask:** xsGetVictoryConditionForSecondaryGameMode arguments?

**Vitruvius:** `int xsGetVictoryConditionForSecondaryGameMode()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int kind = xsGetVictoryConditionForSecondaryGameMode();
}
```

---

### 85

> **They ask:** I want a mercenary to show another lord's name.

**Vitruvius:** With `xsSetUnitPlayerName`. This changes the name of the player that is shown for one unit. It still belongs to the same player.

```xs
void main() {
    xsSetUnitPlayerName(101, "Crassus");
}
```

---

### 86

> **They ask:** How do I remove only the spaces in front?

**Vitruvius:** With `strTrimStart`. It cleans the beginning and leaves the end.

```xs
void main() {
    string clean = strTrimStart("  Roma");
}
```

---

### 87

> **They ask:** What does "Unsync" in the names of some XS functions mean?

**Vitruvius:** Such a function gives another answer on each computer. If it decides anything that happens in the game, the computers no longer agree and the match breaks. Use it for texts and pictures only, or share the value first with `xsSendNetData`.

---

### 88

> **They ask:** Why do my auras not work when I pass -1 for all players?

**Vitruvius:** Tasks are changed for one player at a time. Loop over the players and call it for each.

---

### 89

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> const int cHero = 101;
>
> rule heroHeals
>     active
>     minInterval 10
> {
>     if (!xsDoesUnitExist(cHero)) {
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

**Vitruvius:** This is a habit of other languages: the exclamation mark. There is no `!` for "not". Compare with `== false`. All the rest is as you wrote it.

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

### 90

> **They ask:** How do I find the middle of the map?

**Vitruvius:** With `xsGetMapWidth`. Halve the width, and begin with a float so that nothing is cut off.

```xs
void main() {
    float middle = xsGetMapWidth();
    middle = middle / 2;
    vector center = xsVectorSet(middle, middle, 0.0);
}
```

---

### 91

> **They ask:** How do I spawn a knight at tile 50 50?

**Vitruvius:** With `xsCreateUnit`. It makes the unit and gives its number on the map, or -1 if there was no room. Always look at that number.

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

### 92

> **They ask:** My XS array of positions is too short. Can it grow?

**Vitruvius:** With `xsArrayResizeVector`. Yes. Give the number of the array and the new length.

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
    xsArrayResizeVector(list, 16);
}
```

---

### 93

> **They ask:** Which function tells the AI map type?

**Vitruvius:** With `xsGetMapID`. This one. It gives the number that `ai_info_map_type` set in the map script.

```xs
void main() {
    int type = xsGetMapID();
}
```

---

### 94

> **They ask:** How do I write `for (int i = 2; i <= 50; i++)` in XS?

**Vitruvius:** `for (i = 2; <= 50)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 49 times.

---

### 95

> **They ask:** How do I cut a piece out of a text?

**Vitruvius:** With `strSubstring`. From the first place up to the second, which is not included, as in Python. Places below 0 count from the end.

```xs
void main() {
    string part = strSubstring("Vitruvius", 0, 4);
}
```

---

### 96

> **They ask:** Which number do I give xsEffectAmount to set pierce armor to 4?

**Vitruvius:** 772: the class times 256 plus the value, 3 × 256 + 4. In the script it reads better as `cDamageClassPierce * 256 + 4`, with the attribute `cArmor`.

---

### 97

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> #define cWolf 126
>
> void main() {
>     double middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (int i = 0; i < 12; i++) {
>         double angle = radians(30.0 * i);
>         double x = middle + 10.0 * cos(angle);
>         double y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, vector(x, y, 0.0));
>         if (wolf == -1) {
>             missing += 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- There is no `double`; the kind is called `float`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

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

### 98

> **They ask:** Can my script be kinder on easy difficulty?

**Vitruvius:** With `xsGetDifficulty`. Yes. Mind the order of the numbers: the easier, the larger. `cDifficultyEasiest` is 4 and `cDifficultyExtreme` is -1.

```xs
void main() {
    if (xsGetDifficulty() >= cDifficultyEasy) {
        xsSetPlayerAttribute(1, cAttributeGold, 1000);
    }
}
```

---

### 99

> **They ask:** Which arguments does strTrim have in XS, and in what order?

**Vitruvius:** `string strTrim(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string clean = strTrim("  Roma  ");
}
```

---

### 100

> **They ask:** How do I find the player who sits at this computer?

**Vitruvius:** With `xsUnsyncGetLocalPlayerId`. It gives a different number on each machine. So use it for texts and pictures alone; anything in the game itself that hangs upon it breaks the game for all.

```xs
void main() {
    int me = xsUnsyncGetLocalPlayerId();
}
```

---

### 101

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> int shuffled() {
>     int list = xsArrayCreateInt(8, 0);
>     for (i = 0; < 8) {
>         xsArraySetInt(list, i, i + 1);
>     }
>     for (i = 7; > 0) {
>         int j = xsGetRandomNumberLH(0, i + 1);
>         int kept = list[i];
>         xsArraySetInt(list, i, xsArrayGetInt(list, j));
>         xsArraySetInt(list, j, kept);
>     }
>     return (list);
> }
>
> void main() {
>     int order = shuffled();
>     for (i = 0; < 8) {
>         xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the arrays. There are no square brackets. `xsArrayGetInt(list, i)` reads from an array. All the rest is as you wrote it.

```xs
int shuffled() {
    int list = xsArrayCreateInt(8, 0);
    for (i = 0; < 8) {
        xsArraySetInt(list, i, i + 1);
    }
    for (i = 7; > 0) {
        int j = xsGetRandomNumberLH(0, i + 1);
        int kept = xsArrayGetInt(list, i);
        xsArraySetInt(list, i, xsArrayGetInt(list, j));
        xsArraySetInt(list, j, kept);
    }
    return (list);
}

void main() {
    int order = shuffled();
    for (i = 0; < 8) {
        xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
    }
}
```

---

### 102

> **They ask:** xsTask arguments?

**Vitruvius:** `void xsTask(int objectOrClassId, int actionType, int targetObjectOrClassId, int playerId)`. It gives nothing back. `targetObjectOrClassId` and `playerId` may be left out. For example:

```xs
void main() {
    xsResetTaskAmount();
    xsTaskAmount(cTaskAttrTaskType, 1.0 * cTaskTypeAura);
    xsTaskAmount(cTaskAttrWorkValue1, 1.0);
    xsTaskAmount(cTaskAttrObjectClass, 1.0 * cInfantryClass);
    xsModifyObjectTasks(125, 1, 0);
}
```

---

### 103

> **They ask:** Write a dice game in XS: every 2 minutes each player rolls a die, and with a 6 he gets a knight at tile 60 60.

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

### 104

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
>     wave = wave + 1;
>     int placed = 0;
>     if (riders == -1) {
>         riders = xsArrayCreateInt(1, -1);
>     }
>     xsArrayResizeInt(riders, wave + 2);
>     for (i = 0; < wave + 2) {
>         int rider = xsCreateUnit(cRider, 2, vector(5.0 + i, 5.0, 0.0));
>         if (rider != -1) {
>             xsArraySetInt(riders, placed, rider);
>             placed = placed + 1;
>         }
>     }
>     if (placed > 0) {
>         xsArrayResizeInt(riders, placed);
>         xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
>         xsChatData("Wave %d is riding!", wave);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the vector. `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`. All the rest is as you wrote it.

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

### 105

> **They ask:** How do I check whether a player can already build a castle?

**Vitruvius:** With `xsIsObjectAvailable`. It answers true if the object can be trained or built by that player now.

```xs
void main() {
    if (xsIsObjectAvailable(82, 1)) {
        xsChatData("The Castle Age is here.");
    }
}
```

---

### 106

> **They ask:** Can XS turn a text around?

**Vitruvius:** With `strReverse`. Yes, it gives it backwards.

```xs
void main() {
    string back = strReverse("Roma");
}
```

---

### 107

> **They ask:** Which arguments does xsSendNetData have in XS, and in what order?

**Vitruvius:** `bool xsSendNetData(string callback)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void receive(int sender = 0) {
    xsChatData("Word from player " + sender);
}

void main() {
    xsResetNetData();
    xsSendNetData("receive");
}
```

---

### 108

> **They ask:** Which arguments does strRemovePrefix have in XS, and in what order?

**Vitruvius:** `string strRemovePrefix(string str, string prefix)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string name = strRemovePrefix("map_italia", "map_");
}
```

---

### 109

> **They ask:** why does this xs not load
>
> ```xs
> void sortUp(int list) {
>     int last = xsArrayGetSize(list) - 1;
>     for (round1 = 0; < last) {
>         for (i = 0; < last) {
>             int a = xsArrayGetInt(list, i);
>             int b = xsArrayGetInt(list, i + 1);
>             if (a > b) {
>                 xsArraySetInt(list, i, b);
>                 xsArraySetInt(list, i + 1, a);
>             }
>         }
>     }
> }
>
> void main() {
>     int list = xsArrayCreateInt(5, 0);
>     for (i = 0; < 5) {
>         xsArraySetInt(list, i, xsGetRandomNumberLH(1, 100));
>     }
>     sortUp(list);
>     for (i = 0; < 5) {
>         xsChatData("Place " + i + ": " + xsArrayGetInt(list, i));
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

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

### 110

> **They ask:** How do I give a unit type a new task? I found xsTask.

**Vitruvius:** `xsTask` is outdated, and it overwrites a task that differs only in the class of its target. Fill the fields with `xsTaskAmount` and put the task in its place with `xsModifyObjectTasks`.

```xs
void main() {
    xsResetTaskAmount();
    xsTaskAmount(cTaskAttrTaskType, 1.0 * cTaskTypeAura);
    xsTaskAmount(cTaskAttrWorkValue1, 1.0);
    xsTaskAmount(cTaskAttrObjectClass, 1.0 * cInfantryClass);
    xsModifyObjectTasks(125, 1, 0);
}
```

---

### 111

> **They ask:** What does `xsSetContextPlayer` take and give back?

**Vitruvius:** `void xsSetContextPlayer(int playerNumber)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetContextPlayer(2);
    xsEffectAmount(cAddAttribute, 38, cHitpoints, 10, -2);
}
```

---

### 112

> **They ask:** How do I read the player's zoom?

**Vitruvius:** With `xsUnsyncGetZoom`. It gives the zoom of this machine alone. Do not build the game upon it.

```xs
void main() {
    float zoom = xsUnsyncGetZoom();
}
```

---

### 113

> **They ask:** How do I stop a loop in XS from running forever by accident?

**Vitruvius:** Write `infiniteLoopLimit = 1000;` in the function. Every loop in it then stops after that many repeats, or exactly one more.

---

### 114

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> int least(int a = 0, int b = 0) {
>     if (a < b) {
>         return a;
>     }
>     return b;
> }
>
> int most(int a = 0, int b = 0) {
>     if (a > b) {
>         return a;
>     }
>     return b;
> }
>
> int clamp(int value = 0, int low = 0, int high = 0) {
>     return least(most(value, low), high);
> }
>
> void main() {
>     xsChatData("Clamped: " + clamp(140, 0, 100));
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
int least(int a = 0, int b = 0) {
    if (a < b) {
        return (a);
    }
    return (b);
}

int most(int a = 0, int b = 0) {
    if (a > b) {
        return (a);
    }
    return (b);
}

int clamp(int value = 0, int low = 0, int high = 0) {
    return (least(most(value, low), high));
}

void main() {
    xsChatData("Clamped: " + clamp(140, 0, 100));
}
```

---

### 115

> **They ask:** whats wrong with my for loop in xs

**Vitruvius:** XS has a form of its own: `for (i = 0; < 5)`. No type, no name in the second part, and no third part at all. To count down write `for (i = 5; > 0)`, and it finds the direction by itself.

---

### 116

> **They ask:** Print the Fibonacci numbers below 1000 with XS.

**Vitruvius:** Two numbers are carried along, and their sum becomes the next.

```xs
void main() {
    int a = 0;
    int b = 1;
    while (a < 1000) {
        xsChatData("Fibonacci: " + a);
        int next = a + b;
        a = b;
        b = next;
    }
}
```

---

### 117

> **They ask:** scan the whole map for hills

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

### 118

> **They ask:** How do I turn a civilization number into its name?

**Vitruvius:** With `xsGetCivName`. It takes the number of the civilization, not of a player.

```xs
void main() {
    xsChatData("The " + xsGetCivName(cFranks) + " are coming.");
}
```

---

### 119

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (xsGetPlayerInGame(p) == false) {
>             continue;
>         }
>         float food = xsPlayerAttribute(p, cAttributeFood);
>         food = food + 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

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

### 120

> **They ask:** Regeneration for one unit by XS, with a cap.

**Vitruvius:** The full number is read from his kind, so upgrades count too. When he is dead the rule ends itself.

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

### 121

> **They ask:** How do I switch off several rules at once?

**Vitruvius:** With `xsDisableRuleGroup`. Put them in one group with `group` in their heads, then put the group to sleep.

```xs
void main() {
    xsDisableRuleGroup("finale");
}
```

---

### 122

> **They ask:** xsGetUnitName arguments?

**Vitruvius:** `string xsGetUnitName(int unitId, bool internalName)`. It gives back a `string`. `internalName` may be left out. For example:

```xs
void main() {
    xsChatData("Here comes " + xsGetUnitName(101));
}
```

---

### 123

> **They ask:** How do I read what a technology costs at the moment?

**Vitruvius:** With `xsGetTechAttribute`. Player first, then the technology, then what you want to know. For a cost the last number is the resource.

```xs
void main() {
    int gold = xsGetTechAttribute(1, 22, cTechCost, cAttributeGold);
    xsChatData("Loom costs " + gold + " gold.");
}
```

---

### 124

> **They ask:** How do I make a constant in XS?

**Vitruvius:** Put `const` in front: `const int cKnight = 38;`. Nobody can change it after that.

---

### 125

> **They ask:** How do I make a vector out of three variables? vector(x, y, z) is refused.

**Vitruvius:** With `xsVectorSet`. `vector(...)` takes only plain numbers. For variables and sums there is this function.

```xs
void main() {
    float x = 30.0;
    float y = 45.5;
    vector spot = xsVectorSet(x, y + 2.0, 0.0);
}
```

---

### 126

> **They ask:** Signature of `xsSetUnitCaption`, please.

**Vitruvius:** `bool xsSetUnitCaption(int unitId, string caption)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetUnitCaption(101, "Spartacus");
}
```

---

### 127

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> bool isPrime(int number = 0) {
>     if (number < 2) {
>         return false;
>     }
>     int d = 2;
>     while (d * d <= number) {
>         if (number % d == 0) {
>             return false;
>         }
>         d += 1;
>     }
>     return true;
> }
>
> void main() {
>     for (int i = 2; i <= 50; i++) {
>         if (isPrime(i)) {
>             xsChatData("Prime: " + i);
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- What `return` gives back must stand in round brackets.

The whole script, mended:

```xs
bool isPrime(int number = 0) {
    if (number < 2) {
        return (false);
    }
    int d = 2;
    while (d * d <= number) {
        if (number % d == 0) {
            return (false);
        }
        d = d + 1;
    }
    return (true);
}

void main() {
    for (i = 2; <= 50) {
        if (isPrime(i)) {
            xsChatData("Prime: " + i);
        }
    }
}
```

---

### 128

> **They ask:** What does `xsGetPlayerNumberOfTechs` take and give back?

**Vitruvius:** `int xsGetPlayerNumberOfTechs(int playerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int count = xsGetPlayerNumberOfTechs(1);
}
```

---

### 129

> **They ask:** Signature of `xsUnsyncGetPlayerSelectedUnitIds`, please.

**Vitruvius:** `int xsUnsyncGetPlayerSelectedUnitIds(int arrayId, int playerId)`. It gives back an `int`. `arrayId` and `playerId` may be left out. For example:

```xs
void main() {
    int chosen = xsUnsyncGetPlayerSelectedUnitIds();
}
```

---

### 130

> **They ask:** How many technologies are there for a player?

**Vitruvius:** With `xsGetPlayerNumberOfTechs`. It counts all that exist in the game for him, researched or not. Useful as the end of a loop over technologies.

```xs
void main() {
    int count = xsGetPlayerNumberOfTechs(1);
}
```

---

### 131

> **They ask:** Signature of `xsGetFilePosition`, please.

**Vitruvius:** `int xsGetFilePosition()`. It gives back an `int`. It takes nothing. For example:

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

### 132

> **They ask:** How does an AI run a function of an XS file?

**Vitruvius:** Put `(include "myscript.xs")` at the top of the `.per` file. Then a rule may call a function by its name with `(xs-script-call "main")` among its actions.

---

### 133

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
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
>     wave = wave + 1;
>     int placed = 0;
>     if (riders == -1) {
>         riders = xsArrayCreateInt(1, -1);
>     }
>     xsArrayResizeInt(riders, wave + 2);
>     for (int i = 0; i < wave + 2; i++) {
>         int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
>         if (rider != -1) {
>             xsArraySetInt(riders, placed, rider);
>             placed = placed + 1;
>         }
>     }
>     if (placed > 0) {
>         xsArrayResizeInt(riders, placed);
>         xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
>         xsChatData("Wave %d is riding!", wave);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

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

### 134

> **They ask:** Signature of `xsAddRuntimeEvent`, please.

**Vitruvius:** `bool xsAddRuntimeEvent(string runtimeName, string functionName, int functionArgument)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void greet(int player = 1) {
    xsChatData("Ave, player " + player);
}

void main() {
    xsAddRuntimeEvent("Random Map", "greet", 2);
}
```

---

### 135

> **They ask:** How do I change the longest pause a rule may take?

**Vitruvius:** With `xsSetRuleMaxInterval`. It sets the latest moment by which the named rule must run again.

```xs
void main() {
    xsSetRuleMaxInterval("taxes", 90);
}
```

---

### 136

> **They ask:** I want a number from 1 to 6 by chance in XS.

**Vitruvius:** With `xsGetRandomNumberLH`. The low number can come, the high number never does. So a die from 1 to 6 is written 1, 7.

```xs
void main() {
    int roll = xsGetRandomNumberLH(1, 7);
    xsChatData("Alea iacta est: " + roll);
}
```

---

### 137

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         float food = xsPlayerAttribute(p, cAttributeFood);
>         food = food + 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the exclamation mark. There is no `!` for "not". Compare with `== false`. All the rest is as you wrote it.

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

[Next page](xs_guide_v1_02.md)
