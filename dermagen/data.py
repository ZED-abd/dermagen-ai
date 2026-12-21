"""Read local DermaMNIST+ 64×64 files without touching Test during training."""
import numpy as np

CLASSES = ("akiec", "bcc", "bkl", "df", "mel", "nv", "vasc")
IMAGE_SHAPE = (64, 64, 3)
SPLIT_SIZES = {"train": 7007, "val": 1003, "test": 2005}


def load_split(path, split):
    """Validate one official split and return images in [0, 1] and class indices."""
    if split not in SPLIT_SIZES:
        raise ValueError(f"Unknown split: {split}")
    n = SPLIT_SIZES[split]
    with np.load(path, allow_pickle=False) as archive:
        images = archive[f"{split}_images"]
        labels = archive[f"{split}_labels"]
    if images.dtype != np.uint8 or images.shape != (n, *IMAGE_SHAPE):
        raise ValueError(f"{split}: expected {n} RGB uint8 images at 64×64")
    if labels.shape not in ((n,), (n, 1)) or not np.issubdtype(labels.dtype, np.integer):
        raise ValueError(f"{split}: expected {n} integer labels")
    if np.any(labels < 0) or np.any(labels >= len(CLASSES)):
        raise ValueError(f"{split}: label outside the official class indices")
    return images.astype(np.float32) / 255.0, labels.reshape(-1).astype(np.int64)


def load_for_training(path):
    """Only Train and Validation are read by this entry point."""
    return load_split(path, "train"), load_split(path, "val")
