// Escape from Plataea: counting, hunger, noise and the enemy's answer.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_PHASE = 0;          // 1 count bricks, 2 make ladders, 3 storm, 4 on the wall
const int VAR_WATCHER = 1;        // 1 while a Plataean stands at the counting place
const int VAR_PATROL = 2;         // 1 while the patrol is passing above it
const int VAR_BRICKS = 3;
const int VAR_ALARM = 4;          // set to 1 by noise, or by the fall of the towers
const int VAR_SORTIE = 5;         // 1 when the townsmen have drawn eyes to the far side
const int VAR_BEACONS = 6;        // 1 when the false fire signals are lit
const int VAR_SEND_RESERVE = 7;
const int VAR_SEND_THEBANS = 8;
const int VAR_LOST = 9;           // 1 starved, 2 too few soldiers left

const int MEN_NEEDED = 14;
const int LADDER_WOOD = 200;
const int FOOD_PER_SECOND = 1;
const int NOISE_SECONDS = 40;     // from the first man over the wall to the falling tile
const int RESERVE_DELAY = 10;     // after the alarm
const int SORTIE_GAIN = 45;       // extra seconds bought by the sortie
const int THEBAN_DELAY = 60;

int secondsOnWall = 0;
int secondsSinceAlarm = 0;

// One course of bricks a second, but nobody dares look up while the patrol passes.
void countBricks() {
    if (xsTriggerVariable(VAR_WATCHER) == 1 && xsTriggerVariable(VAR_PATROL) == 0) {
        xsSetTriggerVariable(VAR_BRICKS, xsTriggerVariable(VAR_BRICKS) + 1);
    }
}

void eat() {
    float food = xsPlayerAttribute(1, cAttributeFood) - FOOD_PER_SECOND;
    if (food <= 0.0) {
        food = 0.0;
        xsSetTriggerVariable(VAR_LOST, 1);
    }
    xsSetPlayerAttribute(1, cAttributeFood, food);
}

void spendLadderWood() {
    xsSetPlayerAttribute(1, cAttributeWood, xsPlayerAttribute(1, cAttributeWood) - LADDER_WOOD);
}

// Militia, spearmen, archers and skirmishers.
int soldiersLeft() {
    return (xsGetObjectCount(1, 74) + xsGetObjectCount(1, 93) + xsGetObjectCount(1, 4) + xsGetObjectCount(1, 7));
}

void answerAlarm() {
    secondsSinceAlarm = secondsSinceAlarm + 1;
    int reserveTime = RESERVE_DELAY;
    if (xsTriggerVariable(VAR_SORTIE) == 1) {
        reserveTime = RESERVE_DELAY + SORTIE_GAIN;
    }
    if (secondsSinceAlarm >= reserveTime) {
        xsSetTriggerVariable(VAR_SEND_RESERVE, 1);
    }
    if (secondsSinceAlarm >= THEBAN_DELAY && xsTriggerVariable(VAR_BEACONS) == 0) {
        xsSetTriggerVariable(VAR_SEND_THEBANS, 1);
    }
}

// Called once every game second by the "Tick" trigger.
void plataeaTick() {
    int phase = xsTriggerVariable(VAR_PHASE);
    if (phase == 1) {
        countBricks();
    }
    if (phase <= 2) {
        eat();
    }
    if (phase >= 3 && soldiersLeft() < MEN_NEEDED) {
        xsSetTriggerVariable(VAR_LOST, 2);
    }
    if (phase == 4) {
        secondsOnWall = secondsOnWall + 1;
        if (secondsOnWall >= NOISE_SECONDS) {
            xsSetTriggerVariable(VAR_ALARM, 1);
        }
    }
    if (xsTriggerVariable(VAR_ALARM) == 1) {
        answerAlarm();
    }
}
