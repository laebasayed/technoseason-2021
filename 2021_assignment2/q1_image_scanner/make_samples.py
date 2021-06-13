"""
Generate the sample images used by the Q1 image scanner demo.

This exists so the demo is reproducible without shipping a photo: the assignment
worked on a 256x256 test image, which is what is produced here.
"""

import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


HERE = os.path.dirname(os.path.abspath(__file__))


def text_page(size=256):
    """A dark-on-light page with text-like bars, for thresholding."""
    img = np.ones((size, size, 3), dtype=np.float32) * 0.95

    rng = np.random.RandomState(2021)
    y = 24
    while y < size - 20:
        height = rng.randint(4, 9)
        x = 20
        while x < size - 20:
            word = rng.randint(8, 30)
            if x + word > size - 20:
                break
            img[y:y + height, x:x + word] = 0.12
            x += word + rng.randint(5, 12)
        y += rng.randint(18, 26)

    img[0:8, :] = 0.55
    img[-8:, :] = 0.55
    return img


def texture(size=256):
    """A coloured lattice, visually distinct from the page."""
    img = np.zeros((size, size, 3), dtype=np.float32)
    yy, xx = np.mgrid[0:size, 0:size]
    img[:, :, 0] = (np.sin(xx / 12.0) + 1) / 2
    img[:, :, 1] = (np.cos(yy / 16.0) + 1) / 2
    img[:, :, 2] = ((xx + yy) % 64) / 64.0
    return img


def main():
    samples = os.path.join(HERE, "samples")
    os.makedirs(samples, exist_ok=True)

    for name, arr in (("sample_text.png", text_page()),
                      ("sample_texture.png", texture())):
        path = os.path.join(samples, name)
        plt.imsave(path, np.clip(arr, 0, 1))
        print("wrote", path, arr.shape)


if __name__ == "__main__":
    main()
