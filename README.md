# IvLabs TechnoSeason 2021

Solutions and design work for the **IvLabs** (Robotics & AI Lab, VNIT Nagpur)
**TechnoSeason 2021** recruitment assignment — the annual drive for prospective
summer interns.

This repository is a cleaned-up archive of that submission: code and CAD kept as written,
reorganised into one folder per question, with the simulations re-encoded for inline
viewing and the terminal output of each Python program captured.

| | |
| --- | --- |
| **Year** | 2021 |
| **Organisation** | IvLabs, VNIT Nagpur |
| **Authors** | Laeba Sayed, Jyorti Thakur |

## Contents

- [Assignment 1](#assignment-1)
  - [Basic Electronics](#basic-electronics)
  - [Programming with Python](#programming-with-python)
- [Assignment 2](#assignment-2)
  - [Q1 — Image Scanner](#q1--image-scanner)
  - [Q2 — Image Search Engine](#q2--image-search-engine)
  - [Q3 — Fusion 360 roller skates](#q3--fusion-360-roller-skates)
  - [Q4 — Ethics in A.I.](#q4--ethics-in-ai)
- [Environment](#environment)
- [Known limitations](#known-limitations)

---

# Assignment 1

Two levels: Basic Electronics and Programming with Python.

## Basic Electronics

Two combinational-logic problems, each built and simulated in Multisim, with a screen
recording of every case. The GIFs below are the final 15 seconds of each recording, where
the simulation result is visible.

### Problem 1 — Two-Floor Elevator

> Build the logic of a two-floor elevator and simulate the circuit, satisfying:
> - the elevator moves only when the door is closed;
> - the elevator has one sensor reporting the floor it is on (0 and 1) and a button
>   telling which floor to go to (0 and 1);
> - if the button is pressed on the floor the elevator is already on, return 0;
> - a master switch used by the technician stops the elevator irrespective of the other
>   conditions, with default state 0 (does not stop the elevator).

*Bonus attempted:* implementing the circuit with a single kind of gate and the minimum
number of gates.

![Two-floor elevator simulation](2021_assignment1/basic_electronics/media/problem_1_elevator_sim.gif)

Full video: [`problem_1_elevator_sim.mp4`](2021_assignment1/basic_electronics/problem_1_elevator_sim.mp4)

### Problem 2 — Chemical Plant

> A plant needs a microcontroller-driven system to warn of critical conditions in one of
> its chemical tanks. The tank has sensors monitoring Temperature (T), Pressure (P),
> Fluid Level (F) and Weight (W). Find the minimum threshold-logic realisation that
> notifies the microcontroller (logic high) when any of the following arises:
> - high fluid level and high weight, other parameters low;
> - low temperature, low fluid level, high pressure, high weight;
> - only low temperature, other parameters high;
> - high temperature, high fluid level, other parameters low;
> - low fluid level, low weight, other parameters high;
> - only low weight, other parameters high.

*Bonus attempted:* the whole circuit from a single kind of gate.

![Chemical plant warning simulation](2021_assignment1/basic_electronics/media/problem_2_chemical_plant_sim.gif)

Full video: [`problem_2_chemical_plant_sim.mp4`](2021_assignment1/basic_electronics/problem_2_chemical_plant_sim.mp4)

> **Note on the Multisim links.** The two circuits were hosted on Multisim Live, and those
> share URLs no longer resolve — the hosted circuits appear to have been taken down or
> made private at the provider's end. The screen recordings are the authoritative record
> of the simulations.

Full detail: [`basic_electronics/README.md`](2021_assignment1/basic_electronics/README.md)

## Programming with Python

Four terminal programs, written for the 2021 Python 3.8 runtime. Every program is
interactive — inputs come from the terminal and nothing is hard-coded.

Every program was run end-to-end when this archive was assembled, and each one reaches a
real result: the two worked examples from the brief reproduce exactly (bond `60%`, grade
`3`), and both games are played to a win. The images below are the actual terminal output
of those runs.

| # | Problem | File |
| --- | --- | --- |
| 1 | Bond Strength | [`problem_1_bond_strength.py`](2021_assignment1/python/problem_1_bond_strength.py) — [write-up](2021_assignment1/python/problem_1_bond_strength.md) |
| 2 | Readability Calculator | [`problem_2_readability_calculator.py`](2021_assignment1/python/problem_2_readability_calculator.py) — [write-up](2021_assignment1/python/problem_2_readability_calculator.md) |
| 3 | Connect-Four (7×7) | [`problem_3_connect_four.py`](2021_assignment1/python/problem_3_connect_four.py) — [write-up](2021_assignment1/python/problem_3_connect_four.md) |
| 4 | Tic-Tac-Toe vs computer (bonus) | [`problem_4_bonus_tictactoe.py`](2021_assignment1/python/problem_4_bonus_tictactoe.py) — [write-up](2021_assignment1/python/problem_4_bonus_tictactoe.md) |

### Problem 1 — Bond Strength

> Take the names of two individuals and calculate the "bond" between them:
> 1. Build a string by inserting `bonds` between the two names — `Ross bonds Rachel`.
> 2. From the left, count the occurrence of each letter, each letter counted once, and
>    store those counts.
> 3. Take the first and last digit and add them into the first position of a new number,
>    then the 2nd and 2nd-last, and so on. If a sum exceeds 9, write its digits
>    individually.
> 4. Repeat until the number is between 1 and 100 inclusive.
>
> Output as `The bond between <Name1> and <Name2> is <BondCalculated>%.`

Output for `Ross` / `Rachel`, the worked example in the brief:

![Bond Strength output](2021_assignment1/python/media/problem_1_bond_strength.png)

### Problem 2 — Readability Calculator

> Compute the approximate grade level needed to comprehend a text using the readability
> index `0.0588 * L - 0.296 * S - 15.8`, where `L` is the average number of letters per
> 100 words and `S` the average number of sentences per 100 words. Round to the nearest
> whole number: `16+` above grade 16, `below grade 1` under grade 1.

Output for the sample paragraph in the brief:

![Readability Calculator output](2021_assignment1/python/media/problem_2_readability_calculator.png)

### Problem 3 — Connect-Four

> Implement Connect-Four for two players on a **7×7** board, playable in the terminal
> (no GUI required).

Terminal session — a full game, won by player 1 on a diagonal:

![Connect-Four output](2021_assignment1/python/media/problem_3_connect_four.png)

### Problem 4 — Tic-Tac-Toe (bonus)

> Implement a 3×3 human-vs-computer Tic-Tac-Toe that **never loses** to a human, played
> on the terminal with keys 1–9 mapping to board positions.

The computer opens in the centre, then blocks and finishes its own line:

![Tic-Tac-Toe output](2021_assignment1/python/media/problem_4_bonus_tictactoe.png)

---

# Assignment 2

## Q1 — Image Scanner

Implement an image scanner from scratch with NumPy — **no OpenCV functions** for the
operations themselves, `matplotlib` only for reading and displaying, behind a menu-driven
terminal interface.

| Function | Behaviour |
| --- | --- |
| `crop(image, dist1, dist2, dist3, dist4)` | Crop by distances from left, bottom, right and top edges in pixels |
| `rgb2gray(image)` | `gray = 0.2989·R + 0.5870·G + 0.1140·B` |
| `threshold(image, threshold)` | Binary thresholding to isolate dark written text |
| `resize(image, x_scale, y_scale)` | Scale along x and y axes independently |
| `combo(image1, image2, orientation)` | Combine two images Left-Right or Top-Bottom |
| `rotate(image, direction, angle)` | Rotate `clockwise`/`anticlockwise` by 90 or 180 |
| `rotate_at_angle(image, direction, angle)` *(bonus)* | Rotation at an arbitrary angle via affine transformation |

Every function applied to the same 256×256 image:

![All image scanner operations](2021_assignment2/q1_image_scanner/media/operations.png)

`combo()` in both orientations:

![Combo](2021_assignment2/q1_image_scanner/media/combo.png)

Full detail: [`q1_image_scanner/README.md`](2021_assignment2/q1_image_scanner/README.md)

## Q2 — Image Search Engine

Find the images most similar to a query image: extract colour-histogram features,
concatenate the three channel histograms into one vector, iterate over a dataset folder,
and compare query to dataset with a statistical similarity measure — correlation,
chi-squared, cosine or Bhattacharya distance — behind a user-tunable threshold.

The dataset is the one linked from the 2021 problem statement: 29 images in four folders —
BBT (8), Hobbit (9), HouseMD (6) and The Simpsons (6).

Query: `BBT/bbt1.jpg`, best match `BBT/bbt3.jpg` (correlation 0.9472):

![Query and best match](2021_assignment2/q2_image_search/media/search_result.png)

Top 10 results by correlation, most similar first:

![Ranked results](2021_assignment2/q2_image_search/media/ranking.png)

Full detail: [`q2_image_search/README.md`](2021_assignment2/q2_image_search/README.md)

## Q3 — Fusion 360 roller skates

> **Basic:** Design and simulate roller skates — any design of your choice, dimensionally
> correct, resembling real roller skates as closely as possible (laces not required).
> **Advanced:** Make the roller skates move on a platform, using a Motion Study, and
> submit a video of the simulation.

CAD, three revisions, Fusion 360 `.f3d` (open in Fusion 360 to view):

- [`roller_skates_v1.f3d`](2021_assignment2/q3_fusion360_roller_skates/fusion360/roller_skates_v1.f3d)
- [`roller_skates_v2.f3d`](2021_assignment2/q3_fusion360_roller_skates/fusion360/roller_skates_v2.f3d)
- [`roller_skates_v3.f3d`](2021_assignment2/q3_fusion360_roller_skates/fusion360/roller_skates_v3.f3d)

Motion study:

![Roller-skate motion study](2021_assignment2/q3_fusion360_roller_skates/media/motion_study.gif)

Full video: [`motion_study.mp4`](2021_assignment2/q3_fusion360_roller_skates/motion_study.mp4)

Full detail: [`q3_fusion360_roller_skates/README.md`](2021_assignment2/q3_fusion360_roller_skates/README.md)

## Q4 — Ethics in A.I.

> What do you understand by "Ethics in A.I."?

Compulsory. Minimum 100 words, submitted as a PDF with the assignment, so it is not
included in this repository.

---

# Environment

The work is from 2021 and is kept to that era rather than modernised.

- **Python 3.8.10** with **NumPy 1.21.6** and **Matplotlib 3.5.3** — the releases that
  shipped in 2021
- **Fusion 360**, 2021 edition — the `.f3d` files are that version's format
- **Multisim Live** — the digital-logic circuits were cloud-hosted, see the note under
  Basic Electronics above

```bash
python3 2021_assignment1/python/problem_1_bond_strength.py
```

# Known limitations

- **Q1 and Q2** were originally submitted as Google Colab notebooks. Neither notebook is
  reachable now, so both are re-implemented from the problem statements against the
  2021-era stack, with outputs committed so the results can be checked.
- **`wall_follow.py` is not included.** A third-party reference implementation
  ("Algorithmic Robotics Project 2017", Sinclair Gurny, Duckietown) was in the submission
  folder; it is someone else's work and is left out on purpose.
- **Q4 (Ethics in A.I.)** was a written PDF answer and is likewise not included.
- The **`.f3d`** files are a binary CAD format that GitHub cannot preview — download and
  open them in Fusion 360.
- The submission videos were `.wmv`/`.webm` at 1366×768; they have been re-encoded to
  H.264 MP4 for playback here. The GIFs cover the final 15 seconds of the electronics
  simulations, where the result is visible, and the first part of the motion study.

## License

MIT — see [LICENSE](LICENSE). Original coursework by Laeba Sayed and Jyorti Thakur, 2021.
