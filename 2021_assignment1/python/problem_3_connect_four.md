# Problem 3 — Connect-Four

Assignment 1, Programming with Python.

## Problem statement

Implement the board game **Connect-Four** in two-player mode, using Python, on a **7×7**
board size. The program has to be playable by two players on the terminal. A GUI
interface is not required, though one was allowed.

## Implementation

[`problem_3_connect_four.py`](problem_3_connect_four.py) keeps the board as a 7×7 grid
and asks each player for a column from 1 to 7. The lowest free cell in that column is
filled, and after every move the four directions — horizontal, vertical and the two
diagonals — are scanned for a line of four. Invalid columns are rejected and re-prompted,
and a draw is detected when the board is full.

## Run it

```bash
python3 problem_3_connect_four.py
```

## Output

A complete two-player game, won by player 1 with a diagonal line:

![Connect-Four output](media/problem_3_connect_four.png)
