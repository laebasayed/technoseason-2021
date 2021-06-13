"""
TechnoSeason 2021 - Assignment 2, Question 1: Image Scanner
IvLabs, VNIT Nagpur

A menu-driven image scanner written against NumPy only. No OpenCV functions are
used for any operation: matplotlib is used purely to read and display images,
exactly as the assignment allowed.

Tested with Python 3.8, NumPy 1.21.6, Matplotlib 3.5.3 (the 2021 era stack).

Usage:
    python3 image_scanner.py                 # interactive menu
    python3 image_scanner.py --demo          # run every operation, save results
"""

import argparse
import os
import sys

import numpy as np
import matplotlib
import matplotlib.pyplot as plt


MEDIA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "media")


def load(path):
    """Read an image to a float32 array in 0..1 (H, W) or (H, W, 3)."""
    img = plt.imread(path)
    if img.dtype == np.uint8:
        img = img.astype(np.float32) / 255.0
    if img.ndim == 3 and img.shape[2] == 4:
        img = img[:, :, :3]
    return img


def save(path, img):
    """Write an array back to an image file."""
    out = img[:, :, :3] if img.ndim == 3 and img.shape[2] > 3 else img
    plt.imsave(path, np.clip(out, 0.0, 1.0))


def crop(image, dist1, dist2, dist3, dist4):
    """
    Crop an image.

    dist1, dist2, dist3, dist4 are the distances in pixels from the left edge,
    bottom edge, right edge and top edge respectively.
    """
    h, w = image.shape[:2]
    left, bottom, right, top = int(dist1), int(dist2), int(dist3), int(dist4)

    if left + right >= w or top + bottom >= h:
        raise ValueError("crop distances remove the whole image")

    rows = slice(top, h - bottom)
    cols = slice(left, w - right)
    return image[rows, cols]


def rgb2gray(image):
    """Convert an RGB image to grayscale using the given weights."""
    if image.ndim == 2:
        return image
    r = image[:, :, 0]
    g = image[:, :, 1]
    b = image[:, :, 2]
    return (0.2989 * r) + (0.5870 * g) + (0.1140 * b)


def threshold(image, threshold_value):
    """Binary thresholding: everything darker than the threshold becomes black."""
    gray = rgb2gray(image)
    return np.where(gray < threshold_value, 0.0, 1.0)


def resize(image, x_scale, y_scale):
    """
    Resize by independent x and y scaling factors.

    Nearest-neighbour sampling, implemented with integer index arithmetic so the
    output size is exactly round(x_scale * width) by round(y_scale * height).
    """
    if x_scale <= 0 or y_scale <= 0:
        raise ValueError("scaling factors must be positive")

    h, w = image.shape[:2]
    new_h = max(1, int(round(h * y_scale)))
    new_w = max(1, int(round(w * x_scale)))

    src_rows = np.floor(np.arange(new_h) * (h / new_h)).astype(int)
    src_cols = np.floor(np.arange(new_w) * (w / new_w)).astype(int)
    src_rows = np.clip(src_rows, 0, h - 1)
    src_cols = np.clip(src_cols, 0, w - 1)

    return image[src_rows][:, src_cols]


def combo(image1, image2, orientation):
    """
    Combine two images.

    orientation is 'left-right' (image1 left, image2 right) or
    'top-bottom' (image1 on top, image2 below).
    """
    a, b = image1, image2
    if a.ndim == 3 and b.ndim == 2:
        b = b[:, :, None]
    if b.ndim == 3 and a.ndim == 2:
        a = a[:, :, None]
    if a.ndim == 3 and b.ndim == 3 and a.shape[2] != b.shape[2]:
        n = min(a.shape[2], b.shape[2])
        a, b = a[:, :, :n], b[:, :, :n]

    orientation = orientation.lower()
    if orientation in ("left-right", "lr"):
        height = min(a.shape[0], b.shape[0])
        return np.concatenate([a[:height], b[:height]], axis=1)
    if orientation in ("top-bottom", "tb"):
        width = min(a.shape[1], b.shape[1])
        return np.concatenate([a[:, :width], b[:, :width]], axis=0)
    raise ValueError("orientation must be 'left-right' or 'top-bottom'")


def rotate(image, direction, angle):
    """
    Rotate by 90 or 180 degrees.

    Clockwise is achieved with two array transposes; anticlockwise with the
    mirrored pair. No interpolation is required for these multiples of 90.
    """
    if angle not in (90, 180):
        raise ValueError("angle must be 90 or 180, use rotate_at_angle for others")

    clockwise = direction.lower() == "clockwise"

    if angle == 180:
        return image[::-1, ::-1]

    if clockwise:
        return np.transpose(image, (1, 0) + tuple(range(2, image.ndim)))[:, ::-1]
    return np.transpose(image, (1, 0) + tuple(range(2, image.ndim)))[::-1, :]


def rotate_at_angle(image, direction, angle):
    """
    Bonus: rotate by an arbitrary angle using an affine transformation.

    For every output pixel the source coordinate is computed with the inverse
    rotation matrix, and sampled with nearest neighbour. Sampling happens at the
    array level with NumPy, so there is no dependency on an image library.
    """
    theta = np.deg2rad(angle)
    # Image rows increase downwards, so a clockwise turn in image space is a
    # negative angle in the usual maths convention.
    if direction.lower() == "clockwise":
        theta = -theta

    cos_t, sin_t = np.cos(theta), np.sin(theta)
    h, w = image.shape[:2]

    cy, cx = (h - 1) / 2.0, (w - 1) / 2.0
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    ys = ys - cy
    xs = xs - cx

    src_x = cos_t * xs - sin_t * ys + cx
    src_y = sin_t * xs + cos_t * ys + cy

    inside = (src_x >= 0) & (src_x <= w - 1) & (src_y >= 0) & (src_y <= h - 1)
    sx = np.clip(np.round(src_x).astype(int), 0, w - 1)
    sy = np.clip(np.round(src_y).astype(int), 0, h - 1)

    out = image[sy, sx]
    if out.ndim == 3:
        out[~inside] = 0.0
    else:
        out = out.astype(image.dtype, copy=True)
        out[~inside] = 0.0
    return out


def print_shapes():
    print("  1) crop          -- distances from left, bottom, right, top in pixels")
    print("  2) rgb2gray      -- weighted RGB to grayscale")
    print("  3) threshold     -- binary threshold")
    print("  4) resize        -- x_scale and y_scale")
    print("  5) combo         -- two images, left-right or top-bottom")
    print("  6) rotate        -- clockwise / anticlockwise, 90 or 180")
    print("  7) rotate_at_angle (bonus)")
    print("  0) exit")


def demo(source, out_dir):
    """Run every operation once and write the results to out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    img = load(source)
    print("source:", source, img.shape)

    second = load(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "samples", "sample_texture.png"))

    steps = [
        ("crop", crop(img, 40, 40, 40, 40)),
        ("rgb2gray", rgb2gray(img)),
        ("threshold", threshold(img, 0.55)),
        ("resize", resize(img, 2.0, 0.5)),
        ("combo_left_right", combo(img, second, "left-right")),
        ("combo_top_bottom", combo(img, second, "top-bottom")),
        ("rotate_clockwise_90", rotate(img, "clockwise", 90)),
        ("rotate_anticlockwise_90", rotate(img, "anticlockwise", 90)),
        ("rotate_clockwise_180", rotate(img, "clockwise", 180)),
        ("rotate_at_angle_clockwise_37", rotate_at_angle(img, "clockwise", 37)),
        ("rotate_at_angle_anticlockwise_37", rotate_at_angle(img, "anticlockwise", 37)),
    ]

    for name, result in steps:
        path = os.path.join(out_dir, name + ".png")
        save(path, result)
        print(f"  {name:34s} -> {os.path.basename(path)}  {result.shape}")


def interactive():
    print("TechnoSeason 2021 - Image Scanner")
    path = input("image path: ").strip()
    img = load(path)
    print("loaded", img.shape)

    while True:
        print_shapes()
        choice = input("choice: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                d = [float(input(f"dist{i + 1}: ")) for i in range(4)]
                result = crop(img, *d)
            elif choice == "2":
                result = rgb2gray(img)
            elif choice == "3":
                result = threshold(img, float(input("threshold: ")))
            elif choice == "4":
                xs = float(input("x_scale: "))
                ys = float(input("y_scale: "))
                result = resize(img, xs, ys)
            elif choice == "5":
                other = load(input("second image path: ").strip())
                result = combo(img, other, input("left-right / top-bottom: "))
            elif choice == "6":
                direction = input("clockwise / anticlockwise: ")
                result = rotate(img, direction, int(input("angle 90 or 180: ")))
            elif choice == "7":
                direction = input("clockwise / anticlockwise: ")
                result = rotate_at_angle(img, direction, float(input("angle in degrees: ")))
            else:
                print("invalid choice")
                continue
        except (ValueError, IndexError, OSError) as exc:
            print("error:", exc)
            continue

        save(os.path.join(MEDIA_DIR, "output.png"), result)
        plt.imshow(np.clip(result, 0, 1))
        plt.title(choice)
        plt.axis("off")
        plt.show()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="run every operation")
    parser.add_argument("--image", default=os.path.join(MEDIA_DIR, "input.png"))
    parser.add_argument("--out", default=os.path.join(MEDIA_DIR, "demo"))
    args = parser.parse_args()

    if args.demo:
        demo(args.image, args.out)
    else:
        interactive()


if __name__ == "__main__":
    main()
