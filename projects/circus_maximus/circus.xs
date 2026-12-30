// Circus Maximus: a season of three races, with wagers.
// The countdown, the stakes, the rivals' pace, the places, the prizes and the final account.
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
const int VAR_WINNER = 11;        // the winner's player number; set back to 0 by the trigger that announces it
const int VAR_RACE = 12;          // which race of the season
const int VAR_STAKE = 13;         // the square under your clerk: 1, 2 or 3; 0 for none
const int VAR_STAKED = 14;        // the gold laid on this race
const int VAR_RESET = 15;         // set to 1 here; the answering trigger puts everything back in the stalls
const int VAR_SEASON = 16;        // 1 you end rich, 2 you do not

const int DRIVERS = 4;
const int LAPS = 3;
const int RACES = 3;
const int BETTING_TIME = 30;      // seconds before every start
const int REST_TIME = 6;          // seconds after every finish
const int SMALL_STAKE = 50;
const int LARGE_STAKE = 100;      // the third square is everything you own
const int WIN_PAYS = 3;           // times the stake; a second place gives the stake back
const int GOLD_TO_WIN = 500;

const int BETTING = 0;
const int RACING = 1;
const int RESTING = 2;
const int CHARIOT = 1962;         // the same number as in build.py
const float YOUR_SPEED = 2.0;     // tiles a second
const int SLOWEST_RIVAL = 180;    // hundredths of a tile a second; a rival changes pace on every lap
const int FASTEST_RIVAL = 215;
const int LANE_BONUS = 16;        // for each lane further out, because its road is longer

int phase = BETTING;
int seconds = BETTING_TIME;       // left of the betting or of the rest
int race = 1;
float stake = 0.0;
int winner = 0;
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
    while (player <= DRIVERS && winner == 0) {
        if (xsTriggerVariable(VAR_LAP_BLUE + player - 1) > LAPS) {
            winner = player;
            xsSetTriggerVariable(VAR_WINNER, player);
        }
        player = player + 1;
    }
}

void takeStake() {
    float purse = xsPlayerAttribute(1, cAttributeGold);
    int square = xsTriggerVariable(VAR_STAKE);
    stake = 0.0;
    if (square == 1) {
        stake = SMALL_STAKE;
    }
    if (square == 2) {
        stake = LARGE_STAKE;
    }
    if (square == 3 || stake > purse) {
        stake = purse;            // nobody can lay more than they own
    }
    xsSetPlayerAttribute(1, cAttributeGold, purse - stake);
    xsSetTriggerVariable(VAR_STAKED, xsCeilToInt(stake));   // a scenario variable holds whole numbers only
}

void payPrize() {
    float prize = 0.0;
    if (winner == 1) {
        prize = stake * WIN_PAYS;
    } else if (xsTriggerVariable(VAR_PLACE) == 2) {
        prize = stake;
    }
    xsSetPlayerAttribute(1, cAttributeGold, xsPlayerAttribute(1, cAttributeGold) + prize);
    xsSetTriggerVariable(VAR_STAKED, 0);
}

void nextRace() {
    race = race + 1;
    winner = 0;
    int player = 1;
    while (player <= DRIVERS) {
        xsSetTriggerVariable(VAR_NEXT_BLUE + player - 1, 0);
        xsSetTriggerVariable(VAR_LAP_BLUE + player - 1, 0);
        xsArraySetInt(paceSetFor, player, -1);
        player = player + 1;
    }
    xsSetTriggerVariable(VAR_PLACE, 1);
    xsSetTriggerVariable(VAR_RESET, 1);
    phase = BETTING;
    seconds = BETTING_TIME;
}

void closeSeason() {
    if (xsPlayerAttribute(1, cAttributeGold) >= GOLD_TO_WIN) {
        xsSetTriggerVariable(VAR_SEASON, 1);
    } else {
        xsSetTriggerVariable(VAR_SEASON, 2);
    }
}

// Called once every game second by the "Tick" trigger.
void circusTick() {
    if (paceSetFor < 0) {
        paceSetFor = xsArrayCreateInt(DRIVERS + 1, -1, "circusPaces");
        setPace(1, YOUR_SPEED);
    }
    xsSetTriggerVariable(VAR_RACE, race);
    if (phase == RACING) {
        chooseRivalPaces();
        judge();
        if (winner > 0) {
            payPrize();
            phase = RESTING;
            seconds = REST_TIME;
        }
    } else if (seconds > 0) {
        seconds = seconds - 1;
        if (phase == BETTING) {
            xsSetTriggerVariable(VAR_COUNTDOWN, seconds);
        }
        if (seconds == 0) {
            if (phase == BETTING) {
                takeStake();
                xsSetTriggerVariable(VAR_GO, 1);
                phase = RACING;
            } else if (race < RACES) {
                nextRace();
            } else {
                closeSeason();
            }
        }
    }
}
