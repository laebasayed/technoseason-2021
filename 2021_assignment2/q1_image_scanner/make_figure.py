"""Build the before/after figure used in the Q1 README."""

import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from image_scanner import load, crop, rgb2gray, threshold, resize, combo, rotate, rotate_at_angle

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "media")


def main():
    img = load(os.path.join(MEDIA, "input.png"))
    tex = load(os.path.join(HERE, "samples", "sample_texture.png"))

    panels = [
        ("input\n256x256", img),
        ("crop(40,40,40,40)\n176x176", crop(img, 40, 40, 40, 40)),
        ("rgb2gray", rgb2gray(img)),
        ("threshold(0.55)", threshold(img, 0.55)),
        ("resize(2.0, 0.5)\n512x128", resize(img, 2.0, 0.5)),
        ("rotate clockwise 90", rotate(img, "clockwise", 90)),
        ("rotate anticlockwise 90", rotate(img, "anticlockwise", 90)),
        ("rotate 180", rotate(img, "clockwise", 180)),
        ("rotate_at_angle cw 37", rotate_at_angle(img, "clockwise", 37)),
        ("rotate_at_angle acw 37", rotate_at_angle(img, "anticlockwise", 37)),
    ]

    fig, axes = plt.subplots(2, 5, figsize=(15, 6.6))
    for ax, (title, arr) in zip(axes.ravel(), panels):
        ax.imshow(np.clip(arr if arr.ndim == 3 else np.stack([arr] * 3, -1), 0, 1))
        ax.set_title(title, fontsize=9)
        ax.axis("off")
    fig.suptitle("Question 1 - Image Scanner: every function applied to the same 256x256 image",
                 fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    out = os.path.join(MEDIA, "operations.png")
    fig.savefig(out, dpi=110)
    print("wrote", out)

    fig2, axes2 = plt.subplots(1, 2, figsize=(9, 4))
    for ax, orientation in zip(axes2, ("left-right", "top-bottom")):
        combined = combo(img, tex, orientation)
        ax.imshow(np.clip(combined, 0, 1))
        ax.set_title(f"combo(..., '{orientation}')  {combined.shape[1]}x{combined.shape[0]}",
                     fontsize=9)
        ax.axis("off")
    fig2.suptitle("Question 1 - combo(): two images combined both ways", fontsize=11)
    fig2.tight_layout(rect=(0, 0, 1, 0.92))
    out2 = os.path.join(MEDIA, "combo.png")
    fig2.savefig(out2, dpi=110)
    print("wrote", out2)


if __name__ == "__main__":
    main()
