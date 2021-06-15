"""
TechnoSeason 2021 - Assignment 2, Question 2: Image Search Engine
IvLabs, VNIT Nagpur

Finds the images in a dataset folder that are most similar to a query image.

Approach, as suggested by the assignment:
  1. Extract a colour histogram per colour channel.
  2. Concatenate the three histograms into a single feature vector.
  3. Iterate over the dataset folder and compare feature vectors with a
     statistical similarity measure - correlation, chi-squared, cosine or
     Bhattacharya distance are all implemented below.
  4. Filter matches against a user-tunable threshold and display them.

Written against NumPy only; matplotlib is used to read and show images.
Tested with Python 3.8, NumPy 1.21.6, Matplotlib 3.5.3 (the 2021 era stack).

Usage:
    python3 image_search.py --dataset samples --query samples/query.png
    python3 image_search.py --demo
"""

import argparse
import os

import numpy as np
import matplotlib
import matplotlib.pyplot as plt


HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")


def load(path):
    img = plt.imread(path)
    if img.dtype == np.uint8:
        img = img.astype(np.float32) / 255.0
    if img.ndim == 3 and img.shape[2] == 4:
        img = img[:, :, :3]
    return img


def to_rgb(image):
    """Return an (H, W, 3) array, promoting grayscale input."""
    if image.ndim == 2:
        return np.stack([image] * 3, axis=-1)
    if image.shape[2] == 1:
        return np.repeat(image, 3, axis=2)
    return image[:, :, :3]


def colour_histogram(image, bins=32):
    """
    Per-channel colour histogram, concatenated into one normalised vector.

    Each channel is quantised into `bins` levels and counted, then the counts
    are divided by the pixel total so vectors are comparable regardless of how
    the image is sized. The result has length 3 * bins.
    """
    rgb = to_rgb(image)
    total = float(rgb.shape[0] * rgb.shape[1])

    parts = []
    for channel in range(3):
        values = np.clip(rgb[:, :, channel], 0.0, 1.0).ravel()
        idx = np.minimum((values * bins).astype(int), bins - 1)
        counts = np.bincount(idx, minlength=bins).astype(np.float32)
        parts.append(counts / total)

    return np.concatenate(parts)


def correlation(a, b):
    """Pearson correlation between two histograms; higher is more similar."""
    a = a - a.mean()
    b = b - b.mean()
    denom = np.sqrt((a * a).sum() * (b * b).sum())
    if denom == 0:
        return 0.0
    return float((a * b).sum() / denom)


def chi_squared(a, b):
    """Chi-squared distance; lower is more similar."""
    denom = a + b
    mask = denom > 0
    if not mask.any():
        return 0.0
    return float(0.5 * (((a[mask] - b[mask]) ** 2) / denom[mask]).sum())


def cosine(a, b):
    """Cosine similarity; higher is more similar."""
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        return 0.0
    return float((a * b).sum() / denom)


def bhattacharya(a, b):
    """Bhattacharyya coefficient; higher is more similar."""
    return float(np.sqrt(np.clip(a, 0, None) * np.clip(b, 0, None)).sum())


MEASURES = {
    "correlation": (correlation, "higher"),
    "chi-squared": (chi_squared, "lower"),
    "cosine": (cosine, "higher"),
    "bhattacharya": (bhattacharya, "higher"),
}


def list_images(folder):
    """Collect images from a folder and any subfolders, sorted by path."""
    found = []
    for root, dirs, names in os.walk(folder):
        dirs.sort()
        for name in sorted(names):
            if name.lower().endswith(IMAGE_EXTENSIONS):
                found.append(os.path.join(root, name))
    return found


def score_all(query_vec, paths, measure="correlation"):
    """Score every image in `paths` against the query, best first."""
    fn, direction = MEASURES[measure]

    scored = []
    for path in paths:
        try:
            vec = colour_histogram(load(path))
        except Exception as exc:
            print(f"  skipping {path}: {exc}")
            continue
        scored.append((fn(query_vec, vec), path))

    reverse = direction == "higher"
    scored.sort(key=lambda t: t[0], reverse=reverse)
    return scored


def search(dataset, query_path, measure="correlation", bins=32,
           keep_ratio=1.0, threshold=0.0, show=True):
    """
    Run one query.

    `keep_ratio` takes the top fraction of the ranked list, then `threshold`
    drops whatever scores below (or above, for distance measures) that value.
    Returns the surviving (score, path) pairs.
    """
    paths = [p for p in list_images(dataset) if os.path.abspath(p) != os.path.abspath(query_path)]
    if not paths:
        raise ValueError(f"no images found in {dataset}")

    query_vec = colour_histogram(load(query_path), bins=bins)
    scored = score_all(query_vec, paths, measure=measure)

    keep = max(1, int(round(len(scored) * keep_ratio)))
    scored = scored[:keep]

    fn, direction = MEASURES[measure]
    if direction == "higher":
        matches = [(s, p) for s, p in scored if s >= threshold]
    else:
        matches = [(s, p) for s, p in scored if s <= threshold]

    if show:
        show_matches(query_path, matches, measure)

    return matches


def show_matches(query_path, matches, measure):
    count = len(matches)
    columns = max(1, min(count + 1, 5))
    rows = max(1, int(np.ceil((count + 1) / columns)))

    fig, axes = plt.subplots(rows, columns, figsize=(3 * columns, 3.3 * rows))
    axes = np.atleast_1d(axes).ravel()

    axes[0].imshow(np.clip(to_rgb(load(query_path)), 0, 1))
    axes[0].set_title("query", fontsize=9)

    for ax, (score, path) in zip(axes[1:], matches):
        ax.imshow(np.clip(to_rgb(load(path)), 0, 1))
        ax.set_title(f"{os.path.basename(path)}\n{measure} {score:.3f}", fontsize=8)

    for ax in axes:
        ax.axis("off")
    for ax in axes[count + 1:]:
        ax.axis("off")

    fig.suptitle(f"{count} match(es) by {measure}", fontsize=11)
    fig.tight_layout()
    plt.show()


def demo(query_rel="BBT/bbt1.jpg"):
    dataset = os.path.join(HERE, "dataset")
    query = os.path.join(dataset, *query_rel.split("/"))
    paths = list_images(dataset)

    print(f"dataset: {len(paths)} images in {os.path.basename(dataset)}/ "
          f"(BBT, Hobbit, HouseMD, TSimpsons)")
    print(f"query:   {query_rel}")
    print()
    print(f"  {'image':<24s} {'correlation':>12s} {'chi-squared':>12s} {'cosine':>10s} {'bhattacharya':>13s}")

    query_vec = colour_histogram(load(query))
    rows = []
    for path in paths:
        if os.path.abspath(path) == os.path.abspath(query):
            continue
        vec = colour_histogram(load(path))
        rel = os.path.relpath(path, dataset)
        rows.append((
            rel,
            correlation(query_vec, vec),
            chi_squared(query_vec, vec),
            cosine(query_vec, vec),
            bhattacharya(query_vec, vec),
        ))

    for name, corr, chi, cos, bhat in rows:
        print(f"  {name:<24s} {corr:>12.4f} {chi:>12.4f} {cos:>10.4f} {bhat:>13.4f}")

    print()
    best = max(rows, key=lambda r: r[1])
    print(f"top match by correlation: {best[0]}  ({best[1]:.4f})")

    # how well does correlation separate the query's own show from the others?
    own = query_rel.split("/")[0]
    own_scores = [r[1] for r in rows if r[0].startswith(own + "/")]
    other_scores = [r[1] for r in rows if not r[0].startswith(own + "/")]
    if own_scores and other_scores:
        print(f"same-show correlation: {min(own_scores):.4f}..{max(own_scores):.4f}")
        print(f"other-show correlation: {min(other_scores):.4f}..{max(other_scores):.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
    axes[0].imshow(np.clip(to_rgb(load(query)), 0, 1))
    axes[0].set_title(f"query: {query_rel}", fontsize=9)
    axes[1].imshow(np.clip(to_rgb(load(os.path.join(dataset, *best[0].split("/")))), 0, 1))
    axes[1].set_title(f"best match: {best[0]}\ncorrelation {best[1]:.4f}", fontsize=9)
    for ax in axes:
        ax.axis("off")
    fig.suptitle("Question 2 - Image Search Engine: query vs best match", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    out = os.path.join(HERE, "media", "search_result.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=110)
    print("wrote", out)
    plt.close(fig)

    ranked = score_all(query_vec, [p for p in paths
                                   if os.path.abspath(p) != os.path.abspath(query)],
                       measure="correlation")
    top = ranked[:10]
    fig, axes = plt.subplots(2, 5, figsize=(15, 5.6))
    for ax, (score, path) in zip(axes.ravel(), top):
        ax.imshow(np.clip(to_rgb(load(path)), 0, 1))
        ax.set_title(f"{os.path.relpath(path, dataset)}\n{score:.4f}", fontsize=8)
        ax.axis("off")
    for ax in axes.ravel()[len(top):]:
        ax.axis("off")
    fig.suptitle("Top 10 by correlation, most similar first", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    out2 = os.path.join(HERE, "media", "ranking.png")
    fig.savefig(out2, dpi=110)
    print("wrote", out2)
    plt.close(fig)

    return ranked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", default=os.path.join(HERE, "dataset"))
    parser.add_argument("--query")
    parser.add_argument("--measure", default="correlation", choices=sorted(MEASURES))
    parser.add_argument("--bins", type=int, default=32)
    parser.add_argument("--keep", dest="keep_ratio", type=float, default=1.0,
                        help="fraction of the ranked list to keep, 0..1")
    parser.add_argument("--threshold", type=float, default=None,
                        help="only keep results better than this score")
    parser.add_argument("--demo", action="store_true", help="score the sample set")
    args = parser.parse_args()

    if args.demo:
        demo()
        return

    if not args.query:
        parser.error("--query is required unless --demo is used")

    if args.threshold is None:
        fn, direction = MEASURES[args.measure]
        args.threshold = 0.5 if direction == "higher" else 1.5

    matches = search(args.dataset, args.query, measure=args.measure,
                     bins=args.bins, keep_ratio=args.keep_ratio,
                     threshold=args.threshold)

    print(f"{len(matches)} match(es) by {args.measure}:")
    for score, path in matches:
        print(f"  {score:8.4f}  {path}")


if __name__ == "__main__":
    main()
