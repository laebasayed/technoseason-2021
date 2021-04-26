# Problem 4 — Tic-Tac-Toe (bonus)

Assignment 1, Programming with Python, bonus question.

## Problem statement

Build a 3×3 **human vs computer** Tic-Tac-Toe program which will never lose to a human.
The program should be playable on the terminal with specific keys as input, for example
the keys 1–9 corresponding to the indices of the board — displaying the keys is not
necessary, showing the board is enough. Give proper instructions so the player can find
it easy to play.

## Implementation

[`problem_4_bonus_tictactoe.py`](problem_4_bonus_tictactoe.py) opens by placing the
computer's mark in the centre. Each turn it works through, in order:

1. complete any line of its own mark — horizontal, vertical and both diagonals;
2. block any line the player is about to complete;
3. otherwise take a corner chosen from the cell the player just used;
4. otherwise take the first free cell.

Because blocking is checked before any positional move, the computer never walks into a
loss, which is what makes the "never loses" guarantee hold.

The player marks cells with keys 1–9 mapping to the board column-major: 1–3 the left
column top to bottom, 4–6 the middle, 7–9 the right.

## Run it

```bash
python3 problem_4_bonus_tictactoe.py
```

## Output

A played-out game: the computer opens in the centre, blocks the player's line and then
completes its own:

![Tic-Tac-Toe output](media/problem_4_bonus_tictactoe.png)
