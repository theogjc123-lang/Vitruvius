// Circus Maximus: the countdown, the rivals' pace, the places and the winner.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

// The next line each chariot must cross: 0 the finish, 1 far turn, 2 back straight, 3 near turn.
// The script adds the lane number, so the four of each kind must follow one another.
const int VAR_NEXT_BLUE = 0;
const int VAR_NEXT_RED = 1;
const int VAR_NEXT_GREEN = 2;
const int VAR_NEXT_WHITE = 3;
const int VAR_LAP_BLUE = 4;       // 0 until the chariot first crosses the line, then the lap it is running
const int VAR_LAP_RED = 5;
const int VAR_LAP_GREEN = 6;
const int VAR_LAP_WHITE = 7;
const int VAR_PLACE = 8;          // the Blue driver's place, 1 to 4
const int VAR_COUNTDOWN = 9;
const int VAR_GO = 10;            // set to 1 here, set back to 0 by the trigger that opens the gate
const int VAR_WINNER = 11;        // the winner's player number, 0 during the race

const int DRIVERS = 4;
const int LAPS = 3;
const int FIRST_COUNTDOWN = 20;   // seconds
const int CHARIOT = 1962;         // the same number as in build.py
const float YOUR_SPEED = 2.0;     // tiles a second
const int SLOWEST_RIVAL = 180;    // hundredths of a tile a second; a rival changes pace on every lap
const int FASTEST_RIVAL = 215;
const int LANE_BONUS = 16;        // for each lane further out, because its road is longer

int secondsToStart = FIRST_COUNTDOWN;
int paceSetFor = -1;              // a list: the lap for which each driver's pace was last chosen

void setPace(int player = 0, float speed = 2.0) {
    xsEffectAmount(cSetAttribute, CHARIOT, cMovementSpeed, speed, player);
}

void chooseRivalPaces() {
    int player = 2;
    while (player <= DRIVERS) {
        int lap = xsTriggerVariable(VAR_LAP_BLUE + player - 1);
        if (xsArrayGetInt(paceSetFor, player) != lap) {
            // Made a decimal first: in XS a whole number divided by 100.0 stays whole.
            float pace = xsGetRandomNumberLH(SLOWEST_RIVAL, FASTEST_RIVAL + 1) + (player - 2) * LANE_BONUS;
            setPace(player, pace / 100.0);
            xsArraySetInt(paceSetFor, player, lap);
        }
        player = player + 1;
    }
}

// How many lines a driver has crossed. A new lap begins at line 0, so then the next line is 1.
int progress(int player = 0) {
    int lap = xsTriggerVariable(VAR_LAP_BLUE + player - 1);
    int next = xsTriggerVariable(VAR_NEXT_BLUE + player - 1);
    if (lap == 0) {
        return (0);
    }
    if (next == 0) {
        next = 4;
    }
    return (lap * 4 + next);
}

void judge() {
    int place = 1;
    int player = 2;
    while (player <= DRIVERS) {
        if (progress(player) > progress(1)) {
            place = place + 1;
        }
        player = player + 1;
    }
    xsSetTriggerVariable(VAR_PLACE, place);
    player = 1;                   // if two cross in the same second, the lower number wins: you
    while (player <= DRIVERS && xsTriggerVariable(VAR_WINNER) == 0) {
        if (xsTriggerVariable(VAR_LAP_BLUE + player - 1) > LAPS) {
            xsSetTriggerVariable(VAR_WINNER, player);
        }
        player = player + 1;
    }
}

// Called once every game second by the "Tick" trigger.
void circusTick() {
    if (paceSetFor < 0) {
        paceSetFor = xsArrayCreateInt(DRIVERS + 1, -1, "circusPaces");
        setPace(1, YOUR_SPEED);
    }
    if (secondsToStart > 0) {
        secondsToStart = secondsToStart - 1;
        xsSetTriggerVariable(VAR_COUNTDOWN, secondsToStart);
        if (secondsToStart == 0) {
            xsSetTriggerVariable(VAR_GO, 1);
        }
    }
    if (xsTriggerVariable(VAR_WINNER) == 0) {
        chooseRivalPaces();
        judge();
    }
}
