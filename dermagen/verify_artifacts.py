"""Verify local official Train/Validation and trusted inference weights; never fit or read Test.

Neither the data nor weights are copied or exported. JSON contains aggregate checks only.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from .data import CLASSES, load_for_training

OFFICIAL_MD5 = "b70a2f5635c6199aeaa28c31d7202e1f"


def file_hash(path, algorithm):
    digest = hashlib.new(algorithm)
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_dataset(path):
    """Hash the archive as bytes, then decode Train and Validation arrays only."""
    md5 = file_hash(path, "md5")
    if md5 != OFFICIAL_MD5:
        raise ValueError("Archive différente de DermaMNIST+ 64×64 officielle (MD5).")
    train, validation = load_for_training(path)
    report = {"archive_md5": md5, "test_arrays_read": False, "training_run": False}
    for split, (x, y) in (("train", train), ("validation", validation)):
        counts = np.bincount(y, minlength=len(CLASSES))
        if x.dtype != np.float32 or not np.isfinite(x).all() or x.min() < 0 or x.max() > 1:
            raise ValueError(f"Normalisation invalide : {split}")
        if not (counts > 0).all():
            raise ValueError(f"Classe manquante : {split}")
        report[split] = {"shape": list(x.shape), "dtype": str(x.dtype),
                         "min": float(x.min()), "max": float(x.max()),
                         "class_counts": dict(zip(CLASSES, counts.tolist()))}
        if split == "train":
            quota = np.maximum(int(np.median(counts)) - counts, 0)
            report["train_quotas"] = dict(zip(CLASSES, quota.tolist()))
    return report


def verify_weights(path, model_type):
    """Check a trusted private .weights.h5 using deterministic, inference-only callbacks."""
    from .demo import generate_gallery, load_generator_weights

    model = load_generator_weights(path, model_type)
    first, second = (generate_gallery(model, "df", 4, 42) for _ in range(2))
    if len(first) != 4 or len(second) != 4:
        raise ValueError("La galerie doit fournir quatre images.")
    for (a, _), (b, _) in zip(first, second):
        if a.shape != (64, 64, 3) or a.dtype != np.uint8 or not np.array_equal(a, b):
            raise ValueError("Format ou répétabilité des sorties incorrect.")
    return {"model_type": model_type, "sha256": file_hash(path, "sha256"),
            "shape": [4, 64, 64, 3], "dtype": "uint8", "seed": 42,
            "repeatable_on_this_environment": True, "training_run": False,
            "quality_or_training_provenance_verified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="Archive officielle dermamnist_64.npz")
    parser.add_argument("--cvae-weights", type=Path)
    parser.add_argument("--cgan-weights", type=Path)
    args = parser.parse_args()
    if not any((args.data, args.cvae_weights, args.cgan_weights)):
        parser.error("Indiquer au moins un artefact local à vérifier.")
    report = {}
    if args.data:
        report["data"] = verify_dataset(args.data)
    for name, path in (("cvae", args.cvae_weights), ("cgan", args.cgan_weights)):
        if path:
            report[name] = verify_weights(path, name)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
