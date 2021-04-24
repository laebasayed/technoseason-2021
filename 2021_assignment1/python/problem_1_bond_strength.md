# Problem 1 — Bond Strength

Assignment 1, Programming with Python.

## Problem statement

With a part of astrology being the art of predicting the bond between two humans, build a
program that calculates this bond, giving it a scientific touch. The program takes the
names of two individuals and works like this:

1. Make a string by adding `bonds` between the two names: `Ross bonds Rachel`.
2. Starting from the left, count the occurrence of each letter. Each letter is counted
   only once, and the counts are stored for further manipulation.

   `Ross bonds Rachel` → `2 2 3 1 1 1 1 1 1 1 1`

3. Take the first and the last digit and add them, placing the result in the first
   position of a new number. Then take the 2nd and 2nd-last and add them to the end of
   the new number, and so on. If a sum is more than 9, write the individual digits.

   `2 2 3 1 1 1 1 1 1 1 1` → `3 3 4 2 2 1`

4. Continue this process until the number is between 1 and 100 inclusive, which denotes
   the bond between the individuals.

   `3 3 4 2 2 1` → `4 5 6 4 5 6` → `1 0 5 1 0 5` → `6 0`, final answer **60**

5. Output the result as: `The bond between <Name1> and <Name2> is <BondCalculated>%`.

## Implementation

[`problem_1_bond_strength.py`](problem_1_bond_strength.py) follows the steps literally:
join the names, count each distinct letter once, then repeatedly fold the outer digits
inwards until the number is within 1–100. The letter counts are built with a dictionary
in insertion order, so the first occurrence of each letter determines its position, which
is what makes swapped inputs give different results.

## Run it

```bash
python3 problem_1_bond_strength.py
```

## Output

The worked example from the brief, `Ross` and `Rachel`, produces exactly the documented
answer:

![Bond Strength output](media/problem_1_bond_strength.png)
