# Problem 2 — Readability Calculator

Assignment 1, Programming with Python.

## Problem statement

In many cases a human expert might read a book and decide on the grade for which they
think the book is most appropriate. Imagine an algorithm attempting to figure out the
reading level of a text: implement a program that computes the approximate grade level
needed to comprehend some text, using the readability index

```
index = 0.0588 * L - 0.296 * S - 15.8
```

where `L` is the average number of letters per 100 words in the text and `S` is the
average number of sentences per 100 words. The grade is the index rounded to the nearest
whole number.

- For a grade above 16, output `16+`.
- For a grade below 1, output `below grade 1`.

Notes from the brief:

1. Letters can be any uppercase or lowercase alphabetic characters, but should not
   include punctuation, digits or other symbols.
2. Any sequence of characters ending with `.`, `!` or `?` counts as a sentence. A
   sentence will not have multiple spaces in a row.

Worked example: `Congratulations! Today is your day. You're off to Great Places! You're
off and away!` gives a word count of 14, a letter count of 65 and a sentence count of 4,
therefore `L = 464.285` and `S = 28.571`, so `index = 3.04`, which rounds to **grade 3**.

## Implementation

[`problem_2_readability_calculator.py`](problem_2_readability_calculator.py) counts
letters with `str.isalpha()`, words by whitespace, and sentences by the three terminal
punctuation marks, then applies the index and rounds it.

## Run it

```bash
python3 problem_2_readability_calculator.py
```

## Output

The brief's sample paragraph produces **grade 3**, matching the worked example:

![Readability Calculator output](media/problem_2_readability_calculator.png)
