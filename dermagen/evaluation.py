"""Generate conditioned images and compute fixed-class evaluation metrics.

No model is trained and no dataset is opened at import. Keep the real Test
reserved for the final, frozen evaluation; generated images are pedagogical.
"""
import numpy as np

from .data import CLASSES, IMAGE_SHAPE, load_split

NUM_CLASSES = len(CLASSES)


def _labels(values):
    y = np.asarray(values)
    if y.ndim != 1 and not (y.ndim == 2 and y.shape[1] == 1):
        raise ValueError("Expected a vector of class indices")
    if not np.issubdtype(y.dtype, np.integer) or np.any(y < 0) or np.any(y >= NUM_CLASSES):
        raise ValueError("Class indices must be integers in the official class range")
    return y.reshape(-1).astype(np.int64)


def _images(values, n):
    x = np.asarray(values, dtype=np.float32)
    if x.shape != (n, *IMAGE_SHAPE) or not np.isfinite(x).all() or np.any(x < 0) or np.any(x > 1):
        raise ValueError("Expected finite normalized RGB 64×64 images in [0, 1]")
    return x


def generate_conditioned(generator, quotas, *, seed=42, batch_size=64):
    """Use a trained CVAE decoder or cGAN generator with identical class quotas.

    quotas maps official class names to non-negative image counts. A caller must
    freeze the same quotas for both models using the real Train partition only.
    This function does not fit a generator or read validation/Test data.
    """
    from .generative import LATENT_DIM

    if not isinstance(batch_size, int) or isinstance(batch_size, bool) or batch_size < 1:
        raise ValueError("batch_size must be a positive integer")
    if not isinstance(quotas, dict) or set(quotas) - set(CLASSES):
        raise ValueError("Use official class names as quota keys")
    counts = [quotas.get(name, 0) for name in CLASSES]
    if any(not isinstance(n, (int, np.integer)) or isinstance(n, (bool, np.bool_)) or n < 0 for n in counts):
        raise ValueError("Quotas must be non-negative integers")
    labels = np.repeat(np.arange(NUM_CLASSES, dtype=np.int64), counts)
    if not len(labels):
        raise ValueError("At least one synthetic image is required")
    rng = np.random.default_rng(seed)
    out = []
    eye = np.eye(NUM_CLASSES, dtype=np.float32)
    for start in range(0, len(labels), batch_size):
        batch_labels = labels[start:start + batch_size]
        latent = rng.standard_normal((len(batch_labels), LATENT_DIM), dtype=np.float32)
        out.append(_images(generator([latent, eye[batch_labels]], training=False), len(batch_labels)))
    return np.concatenate(out), labels


def augment_training(train_images, train_labels, synthetic_images, synthetic_labels):
    """Return a new training set only. Never pass validation or Test as Train."""
    real_y, synthetic_y = _labels(train_labels), _labels(synthetic_labels)
    real_x, synthetic_x = _images(train_images, len(real_y)), _images(synthetic_images, len(synthetic_y))
    return np.concatenate([real_x, synthetic_x]), np.concatenate([real_y, synthetic_y])


def classification_metrics(y_true, y_pred):
    """Confusion matrix, accuracy, macro F1, balanced accuracy and class recalls.

    Rows are true classes; columns predicted classes. Macro F1 uses the fixed
    seven official classes, with zero for undefined F1. Balanced accuracy
    averages recalls on classes present in y_true; absent recall is NaN.
    """
    target, predicted = _labels(y_true), _labels(y_pred)
    if not len(target) or len(target) != len(predicted):
        raise ValueError("Labels must be non-empty and equally sized")
    matrix = np.zeros((NUM_CLASSES, NUM_CLASSES), dtype=np.int64)
    np.add.at(matrix, (target, predicted), 1)
    tp = np.diag(matrix).astype(float)
    support = matrix.sum(axis=1)
    guessed = matrix.sum(axis=0)
    recall = np.divide(tp, support, out=np.full(NUM_CLASSES, np.nan), where=support != 0)
    denom = support + guessed
    f1 = np.divide(2 * tp, denom, out=np.zeros(NUM_CLASSES), where=denom != 0)
    return {
        "confusion_matrix": matrix,
        "accuracy": float(tp.sum() / len(target)),
        "macro_f1": float(f1.mean()),
        "balanced_accuracy": float(np.nanmean(recall)),
        "recall_by_class": dict(zip(CLASSES, recall.tolist())),
        "support_by_class": dict(zip(CLASSES, support.tolist())),
    }


def evaluate_frozen_test(model, path, *, checkpoints_frozen=False, batch_size=64):
    """Read real Test only after explicit confirmation all choices are frozen.

    Call once per frozen scenario and archive results; do not use them to tune.
    The function cannot independently verify the user's experimental protocol.
    """
    if checkpoints_frozen is not True:
        raise ValueError("Freeze all model choices and checkpoints before opening Test")
    if not isinstance(batch_size, int) or isinstance(batch_size, bool) or batch_size < 1:
        raise ValueError("batch_size must be a positive integer")
    images, labels = load_split(path, "test")
    probabilities = np.asarray(model.predict(images, batch_size=batch_size, verbose=0))
    if probabilities.shape != (len(labels), NUM_CLASSES) or not np.isfinite(probabilities).all():
        raise ValueError("Expected finite classifier scores for all seven classes")
    return classification_metrics(labels, probabilities.argmax(axis=1))
