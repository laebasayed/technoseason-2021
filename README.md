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

## Assignment 1

| Question | Where |
| --- | --- |
| Basic Electronics — two-floor elevator, chemical-plant warning system | [`basic_electronics/README.md`](2021_assignment1/basic_electronics/README.md) |
| Programming with Python — four terminal programs | [`python/README.md`](2021_assignment1/python/README.md) |

## Assignment 2

| Question | Where |
| --- | --- |
| Q1 — Image Scanner, NumPy only, no OpenCV | [`q1_image_scanner/README.md`](2021_assignment2/q1_image_scanner/README.md) |
| Q2 — Image Search Engine, colour histograms | [`q2_image_search/README.md`](2021_assignment2/q2_image_search/README.md) |
| Q3 — Fusion 360 roller skates with a Motion Study | [`q3_fusion360_roller_skates/README.md`](2021_assignment2/q3_fusion360_roller_skates/README.md) |
| Q4 — Ethics in A.I. | Written answer, not included |

Each question's README carries its problem statement, what was implemented, and the
results. Every Python program was executed when this archive was assembled; the output
images in those READMEs are the real terminal output of those runs.

## Environment

The work is from 2021 and is kept to that era rather than modernised.

- **Python 3.8.10** with **NumPy 1.21.6** and **Matplotlib 3.5.3** — the releases that
  shipped in 2021
- **Fusion 360**, 2021 edition — the `.f3d` files are that version's format
- **Multisim Live** — the digital-logic circuits were cloud-hosted, see the note in
  [`basic_electronics/README.md`](2021_assignment1/basic_electronics/README.md)

```bash
python3 2021_assignment1/python/problem_1_bond_strength.py
```

## Known limitations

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
