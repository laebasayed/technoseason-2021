# Q1 — Image Scanner (2021)

TechnoSeason 2021, Assignment 2, Question 1.

## Problem statement

Implement an image scanner using the **NumPy** library that executes the functions
below. Do not use any functions from the **OpenCV** library for these tasks — for
reading and displaying the image, use **matplotlib**. Everything has to be implemented
from scratch, wrapped up in a nice menu-driven format (no GUI).

| Function | Expected behaviour |
| --- | --- |
| `crop(image, dist1, dist2, dist3, dist4)` | Crop the image, where the distances are from the left edge, bottom edge, right edge and top edge respectively, in pixels |
| `rgb2gray(image)` | Convert RGB to grayscale with `grayscale = 0.2989*R + 0.5870*G + 0.1140*B` |
| `threshold(image, threshold)` | Binary thresholding, so only the dark written text remains |
| `resize(image, x_scale, y_scale)` | Resize by scaling factors along the x and y axes, e.g. `x_scale=2, y_scale=0.5` |
| `combo(image1, image2, orientation)` | Combine two images in a `Left-Right` or `Top-Bottom` orientation |
| `rotate(image, direction, angle)` | Rotate where `direction` is `clockwise`/`anticlockwise` and `angle` is 90 or 180 |
| `rotate_at_angle(image, direction, angle)` *(bonus)* | Rotate at an arbitrary angle, hint: affine transformation, e.g. anticlockwise 37° |

The input image was 256×256.

## Implementation

[`image_scanner.py`](image_scanner.py) — NumPy only. `matplotlib.pyplot.imread` and
`imsave` handle file I/O, which the assignment permitted.

- `crop`, `rgb2gray`, `threshold`, `resize`, `combo` and `rotate` are pure array
  slicing and arithmetic — no library calls.
- `resize` resamples with nearest-neighbour index arithmetic, so the output size is
  exactly `round(x_scale*w) × round(y_scale*h)`.
- `rotate` uses transposes for the 90° cases, and a flip for 180°, so no interpolation
  is needed and no pixels are invented.
- `rotate_at_angle` builds the inverse rotation matrix over a coordinate grid and samples
  with nearest neighbour, so arbitrary angles work with NumPy alone.

One subtlety: image rows increase *downwards*, so a clockwise turn in image space is a
negative angle in the usual maths convention. Getting that sign wrong silently rotates
the wrong way, which is why the 37° result is checked against the 90° result in the
tests below.

## Run it

```bash
# interactive menu
python3 image_scanner.py

# run every operation on the bundled sample and write the results to media/demo/
python3 image_scanner.py --demo
```

Regenerate the sample inputs and the figures in this README:

```bash
python3 make_samples.py
python3 make_figure.py
```

## Every function on the same 256×256 image

![All operations](media/operations.png)

## `combo()` in both orientations

![Combo](media/combo.png)

## Correctness

The operations are checked against properties instead of eyeballing the output:

| Check | Result |
| --- | --- |
| `crop` returns `(176,176,3)` for `crop(img,40,40,40,40)` and matches `img[40:-40,40:-40]` | pass |
| Asymmetric distances `crop(img,10,20,30,40)` gives `(196,216,3)` | pass |
| `rgb2gray` equals the weighted sum of the channels | pass |
| `threshold` output contains only `{0,1}` | pass |
| `resize` is the identity at 1:1, and `(2.0,0.5)` gives `512×128` | pass |
| `combo` puts image1 on the left / top as specified | pass |
| Two 90° clockwise rotations equal one 180° rotation | pass |
| Four 90° clockwise rotations return the original image | pass |
| 90° clockwise moves the top-left pixel to the top-right | pass |
| `rotate_at_angle(…, 0)` is the identity | pass |
| `rotate_at_angle(…, 90)` matches `rotate(…, 90)` in both directions | pass |

## Environment

Python 3.8.10 with NumPy 1.21.6 and Matplotlib 3.5.3 — the 2021 era releases — so the
code also matches what the brief expected to be run on.
