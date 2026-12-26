"""Verify archived aggregate matrices and render the CNN history comparison.

No TensorFlow, model loading, image data or predictions: verification is purely
arithmetic on existing count matrices and epoch logs. Run from the repository:
    python results/verify_historical_figures.py [--render]
Rendering requires matplotlib; verification requires only the standard library.
"""
from argparse import ArgumentParser
from pathlib import Path
import csv
import math

ROOT = Path(__file__).resolve().parent
CLASSES = ("akiec", "bcc", "bkl", "df", "mel", "nv", "vasc")
SCENARIOS = {
    "real_only": "Réel seul",
    "classic_augmentation": "Augmentation classique",
    "oversampling": "Sur-échantillonnage",
    "real_plus_cvae": "Réel + CVAE",
    "tstr_cvae": "TSTR CVAE",
    "real_plus_cgan": "Réel + cGAN",
    "tstr_cgan": "TSTR cGAN",
}
GEN = ("ae", "vae", "cvae", "cgan")


def records(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def matrix(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.reader(stream))
    assert tuple(rows[0][1:]) == CLASSES, path
    assert tuple(row[0] for row in rows[1:]) == CLASSES, path
    values = [[int(v) for v in row[1:]] for row in rows[1:]]
    assert len(values) == 7 and all(len(r) == 7 for r in values), path
    assert all(x >= 0 for row in values for x in row), path
    return values


def counts(m):
    return tuple(map(sum, m))


def metrics(m):
    row_totals = counts(m)
    col_totals = tuple(map(sum, zip(*m)))
    tp = [m[i][i] for i in range(7)]
    assert all(n > 0 for n in row_totals)
    recalls = [t / n for t, n in zip(tp, row_totals)]
    return {
        "accuracy": sum(tp) / sum(row_totals),
        "macro_f1": sum(2*t/(r+c) for t, r, c in zip(tp,row_totals,col_totals)) / 7,
        "balanced_accuracy": sum(recalls) / 7,
        **dict(zip(("recall_" + c for c in CLASSES), recalls)),
    }


def history(key):
    name = "cnn_reference_last_three_epochs" if key == "real_only" else key
    rows = records(ROOT / "learning_curves" / (name + ".csv"))
    # Keras CSVLogger stores zero-based epochs; cGAN custom log is 1-based.
    wanted = (
        list(range(1, 16)) if key == "cgan" else
        list(range(9, 12)) if key == "real_only" else
        list(range(15 if key in GEN else 12))
    )
    assert [int(row["epoch"]) for row in rows] == wanted, key
    for row in rows:
        assert all(math.isfinite(float(value)) for value in row.values()), key
        assert all(float(v) >= 0 for k, v in row.items() if k.startswith("loss") or k == "val_loss"), key
        assert all(0 <= float(row[k]) <= 1 for k in ("accuracy", "val_accuracy") if k in row), key
    return rows


def verify():
    known = records(ROOT / "historical_metrics_full.csv")
    assert len(known) == 14
    support = {
        "validation": (33, 52, 110, 12, 111, 671, 14),
        "test": (66, 103, 220, 23, 223, 1341, 29),
    }
    for row in known:
        split, scenario = row["split"], row["scenario"]
        assert int(row["seed"]) == 42
        m = matrix(ROOT / "confusion_matrices" / f"{split}_{scenario}.csv")
        assert counts(m) == support[split], (split, scenario, counts(m))
        for key, value in metrics(m).items():
            # Source table precision: six decimal places.
            assert abs(float(row[key]) - value) <= 0.0000005001, (split, scenario, key, value, row[key])
    m_ref = matrix(ROOT / "confusion_matrices/reference_validation_real_only.csv")
    assert m_ref == matrix(ROOT / "confusion_matrices/validation_real_only.csv")
    m_majority = matrix(ROOT / "confusion_matrices/reference_validation_majority.csv")
    assert counts(m_majority) == support["validation"]
    assert all(col == 5 or v == 0 for row in m_majority for col, v in enumerate(row))
    for key in (*SCENARIOS, *GEN):
        history(key)
    print("OK: 14 matrices, 140 métriques, 2 matrices de référence et 11 journaux historiques (référence partielle).")


def render():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(12.4, 8.3), sharex=True, layout="constrained")
    metrics_to_plot = (
        ("loss", "Perte Train"), ("val_loss", "Perte Validation"),
        ("accuracy", "Accuracy Train"), ("val_accuracy", "Accuracy Validation"),
    )
    for key, title in SCENARIOS.items():
        rows = history(key)
        x = [int(row["epoch"]) + 1 for row in rows]
        for ax, (metric, label) in zip(axes.flat, metrics_to_plot):
            ax.plot(x, [float(row[metric]) for row in rows],
                    marker="o" if key == "real_only" else None,
                    linestyle="--" if key == "real_only" else "-",
                    label=title + (" (3 dernières époques)" if key == "real_only" else ""))
            ax.set_title(label)
            ax.set_xlabel("Époque")
            ax.set_xlim(1,12)
            ax.set_xticks(range(1,13))
            ax.grid(alpha=.2)
    for ax in axes[1]: ax.set_ylim(0,1)
    axes[0, 0].legend(fontsize="small")
    fig.suptitle("DermaGen AI — Historiques CNN conservés (graine 42)\nComparaison des courbes Train et Validation, sans évaluation supplémentaire")
    fig.savefig(ROOT / "figures/learning_cnn_comparison_from_csv.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--render", action="store_true")
    args = cli.parse_args()
    verify()
    if args.render:
        render()
