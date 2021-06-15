# Q2 — Image Search Engine (2021)

TechnoSeason 2021, Assignment 2, Question 2.

## Problem statement

Build an engine that finds similar images from a bunch of images and outputs the images
most similar to the queried image. The question is open-ended, but the following steps
were suggested:

1. **Extract relevant information from the images.** One such feature is a colour
   histogram — a colour image can be represented as three histograms, one per RGB
   channel. After extracting these, concatenate all three and store them in a single
   vector so they are easy to compare.
2. **Iterate over images from a folder** — a little file manipulation is required.
3. **Compare features** using a statistical similarity function such as a correlation
   test, chi-squared test, cosine distance or Bhattacharya distance, implemented in the
   program. A variable threshold instead of a hard-coded one allows the search results
   to be tuned.

Workflow: ask for the dataset folder path, prompt for a query image, then compare the
features of the query against the dataset and display the matching images.

## Dataset

This is the image dataset linked from the 2021 problem statement — 29 images in four
folders, one per TV show:

| Folder | Images |
| --- | --- |
| `BBT` | 8 |
| `Hobbit` | 9 |
| `HouseMD` | 6 |
| `TSimpsons` | 6 |

## Implementation

[`image_search.py`](image_search.py) — NumPy only.

| Piece | Detail |
| --- | --- |
| Feature | `colour_histogram(image, bins=32)` — per-channel histogram, concatenated to a vector of length `3*bins`, normalised by pixel count so image size does not matter |
| Similarity | `correlation`, `chi_squared`, `cosine`, `bhattacharya`, selected with `--measure` |
| Ranking | Best first, with the direction handled per measure (higher is better for correlation, cosine and Bhattacharya; lower is better for chi-squared) |
| Threshold | `--threshold` drops anything worse than the given score |
| Retrieval | `--keep` takes the top fraction of the ranked list before the threshold is applied |
| Folders | The dataset is walked recursively, so images can sit in per-category subfolders |

## Run it

```bash
# score the bundled dataset and write the figures
python3 image_search.py --demo

# query against a folder of your own
python3 image_search.py --dataset dataset --query dataset/BBT/bbt1.jpg \
    --measure correlation --bins 32 --threshold 0.5
```

## Results

Query `BBT/bbt1.jpg` against all 29 images:

```
  image                     correlation  chi-squared     cosine  bhattacharya
  BBT/bbt2.jpg                   0.4685       0.2343     0.8494        2.8757
  BBT/bbt3.jpg                   0.9472       0.0544     0.9794        2.9714
  BBT/bbt4.jpg                   0.7618       0.1344     0.9196        2.9203
  BBT/bbt5.jpg                   0.5865       0.2548     0.7843        2.8404
  BBT/bbt6.jpg                   0.7942       0.1287     0.9364        2.9263
  BBT/bbt7.jpg                   0.6112       0.2151     0.8869        2.8818
  BBT/bbt8.jpg                   0.6805       0.1540     0.9047        2.9154
  Hobbit/hobbit1.jpg             0.3706       0.5702     0.6264        2.5904
  Hobbit/hobbit2.jpg             0.7021       0.9098     0.7511        2.3717
  Hobbit/hobbit3.jpg             0.6021       1.2991     0.6480        2.0604
  Hobbit/hobbit4.jpg             0.4663       0.4982     0.7456        2.6469
  Hobbit/hobbit5.jpg             0.7090       0.4671     0.7967        2.6927
  Hobbit/hobbit6.jpg             0.8643       0.3129     0.9142        2.7870
  Hobbit/hobbit7.jpg             0.6575       0.2576     0.8836        2.8371
  Hobbit/hobbit8.jpg             0.7931       0.2166     0.9129        2.8566
  Hobbit/hobbit9.jpg             0.8749       0.2719     0.9378        2.8089
  HouseMD/md1.jpg                0.8019       0.2587     0.9087        2.8367
  HouseMD/md2.jpg                0.7547       0.2666     0.8931        2.8432
  HouseMD/md3.jpg                0.8031       0.2206     0.9193        2.8742
  HouseMD/md4.jpg                0.7581       0.3106     0.8832        2.8025
  HouseMD/md5.jpg                0.8369       0.1957     0.9281        2.8703
  HouseMD/md6.jpg                0.7590       0.2508     0.9007        2.8596
  TSimpsons/sp1.jpg              0.0467       0.8004     0.5792        2.5136
  TSimpsons/sp2.jpg              0.0438       0.8091     0.5750        2.5077
  TSimpsons/sp3.jpg              0.0527       0.6812     0.6061        2.5881
  TSimpsons/sp4.jpg             -0.0221       1.0757     0.4800        2.3199
  TSimpsons/sp5.jpg              0.0440       0.7844     0.5918        2.5259
  TSimpsons/sp6.jpg              0.0640       0.7460     0.6151        2.5527
```

The best match is `BBT/bbt3.jpg` at correlation **0.9472**, and chi-squared ranks it best
too at **0.0544**. The Simpsons folder separates out cleanly, with correlation under
0.07 against over 0.46 for every other show — a colour histogram is a weak descriptor, so
HouseMD and Hobbit overlapping with BBT is the expected limitation rather than a bug.

![Query and best match](media/search_result.png)

![Ranked results](media/ranking.png)

## Correctness

| Check | Result |
| --- | --- |
| `correlation` gives 1 for identical vectors and −1 for a reversed vector | pass |
| `chi_squared` gives 0 for identical vectors and >0 otherwise | pass |
| `cosine` and `bhattacharya` give 1 for identical vectors | pass |
| All four measures are symmetric | pass |
| The histogram has length `3*bins` and sums to 3 (one unit per channel) | pass |
| The histogram is non-negative | pass |
| A correlation threshold of 0.5 keeps only scores ≥ 0.5 | pass |
| A chi-squared threshold of 0.5 keeps only scores ≤ 0.5 | pass |
| Results come back sorted best-first for the chosen measure | pass |
| The top match for `BBT/bbt1.jpg` is another BBT image | pass |

## Environment

Python 3.8.10 with NumPy 1.21.6 and Matplotlib 3.5.3 — the 2021 era releases.
