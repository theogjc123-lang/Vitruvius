// The Sphinx of Thebes: which riddle is asked, the time to answer, and the judgement.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).
// The script never sees the words of a riddle. It knows only its number, and which square is right.

const int VAR_ASK = 0;            // the number of the riddle now asked, 0 between riddles
const int VAR_SQUARE = 1;         // where you stand: 1, 2 or 3; 0 for nowhere
const int VAR_CORRECT = 2;        // the right square; the trigger that shows a riddle sets it
const int VAR_RIDDLES = 3;        // how many riddles there are; a trigger sets it at the start
const int VAR_SECONDS = 4;
const int VAR_RIGHT = 5;          // riddles you have solved
const int VAR_LIVES = 6;
const int VAR_VERDICT = 7;        // 1 right, 2 wrong; set back to 0 by the trigger that answers it
const int VAR_ENDING = 8;         // 1 you win, 2 you lose

const int TO_SOLVE = 5;
const int LIVES = 3;
const int THINKING = 30;          // seconds for each riddle
const int PAUSE = 6;              // seconds between them

int seconds = PAUSE;
int asked = 0;                    // the number of the riddle on the screen, 0 in a pause
int right = 0;
int lives = LIVES;
int used = -1;                    // a list: 1 for every riddle that has been asked
int left = 0;                     // riddles not asked yet
bool over = false;

// Draw one of the riddles that are left: count off that many unused ones.
int drawRiddle() {
    int steps = xsGetRandomNumberLH(1, left + 1);   // 1 to left: the upper limit is never drawn
    int riddle = 0;
    while (steps > 0) {
        riddle = riddle + 1;
        if (xsArrayGetInt(used, riddle) == 0) {
            steps = steps - 1;
        }
    }
    xsArraySetInt(used, riddle, 1);
    left = left - 1;
    return (riddle);
}

void judge() {
    if (xsTriggerVariable(VAR_SQUARE) == xsTriggerVariable(VAR_CORRECT)) {
        right = right + 1;
        xsSetTriggerVariable(VAR_VERDICT, 1);
    } else {
        lives = lives - 1;
        xsSetTriggerVariable(VAR_VERDICT, 2);
    }
    asked = 0;
    seconds = PAUSE;
    if (right >= TO_SOLVE) {
        over = true;
        xsSetTriggerVariable(VAR_ENDING, 1);
    } else if (lives <= 0) {
        over = true;
        xsSetTriggerVariable(VAR_ENDING, 2);
    }
}

// Called once every game second by the "Tick" trigger.
void sphinxTick() {
    if (used < 0) {
        left = xsTriggerVariable(VAR_RIDDLES);
        used = xsArrayCreateInt(left + 1, 0, "sphinxUsed");
    }
    if (over == false) {
        seconds = seconds - 1;
        if (seconds <= 0) {
            if (asked == 0) {
                asked = drawRiddle();
                seconds = THINKING;
            } else {
                judge();
            }
        }
    }
    xsSetTriggerVariable(VAR_ASK, asked);
    xsSetTriggerVariable(VAR_SECONDS, seconds);
    xsSetTriggerVariable(VAR_RIGHT, right);
    xsSetTriggerVariable(VAR_LIVES, lives);
}
