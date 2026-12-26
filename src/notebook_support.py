"""Shared, explicit data and checkpoint helpers for the numbered notebooks."""
import json
from pathlib import Path
from datetime import datetime, timezone
import numpy as np

from dermagen.data import CLASSES, IMAGE_SHAPE, load_for_training
from dermagen.verify_artifacts import OFFICIAL_MD5, file_hash

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "configs/historical_protocol.json").read_text(encoding="utf-8"))
DATA = ROOT / "data/dermamnist_64.npz"


def configure(seed=42):
    """Set the same seed; on a fresh GPU runtime cap TensorFlow at 11000 MiB."""
    import tensorflow as tf
    gpus = tf.config.list_physical_devices("GPU")
    if gpus:
        try:
            tf.config.set_visible_devices(gpus[0], "GPU")
            tf.config.set_logical_device_configuration(
                gpus[0], [tf.config.LogicalDeviceConfiguration(memory_limit=11000)]
            )
        except RuntimeError as exc:
            raise RuntimeError("Redémarrer le runtime GPU avant les notebooks numérotés.") from exc
    tf.keras.utils.set_random_seed(seed)
    return tf


def inputs(real_training=False):
    """Default: small artificial fixtures; actual training requires an explicit flag."""
    if real_training:
        if not DATA.is_file() or file_hash(DATA, "md5") != OFFICIAL_MD5:
            raise ValueError("Archive locale officielle requise. Voir data/README.md.")
        return load_for_training(DATA)
    rng = np.random.default_rng(42)
    # Random tensors are software fixtures, not dermatological images.
    x = rng.random((len(CLASSES), *IMAGE_SHAPE), dtype=np.float32)
    y = np.arange(len(CLASSES), dtype=np.int64)
    return (x, y), (x.copy(), y.copy())


def fresh_run(stage):
    """Allocate a separate local directory; never overwrite historical weights."""
    target = ROOT / "artifacts" / "numbered_runs" / (
        stage + "-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
    target.mkdir(parents=True, exist_ok=False)
    return target
