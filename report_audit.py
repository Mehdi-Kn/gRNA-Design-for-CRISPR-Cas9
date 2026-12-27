"""Audit completeness of fictional software reports. No biological inputs."""

import csv
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
FIELDS = ["software_version", "input_checksum", "run_date", "review_note"]


def count(rows):
    if not rows or len({row["report"] for row in rows}) != len(rows):
        raise ValueError("Missing or duplicate reports")
    if any(row[field] not in {"0", "1"} for row in rows for field in FIELDS):
        raise ValueError("Expected binary indicators")
    return [
        (field, sum(int(row[field]) for row in rows), len(rows)) for field in FIELDS
    ]


def main():
    with (ROOT / "data/example/reports.csv").open() as stream:
        stats = count(list(csv.DictReader(stream)))
    for folder in ("tables", "figures"):
        (ROOT / "results" / folder).mkdir(exist_ok=True, parents=True)
    with (ROOT / "results/tables/completeness.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["field", "present", "reports"])
        writer.writerows(stats)
    fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
    labels = [field.replace("_", " ").capitalize() for field, n, total in stats]
    bars = ax.barh(
        labels, [n for field, n, total in stats], color="#12685e", height=0.6
    )
    ax.bar_label(
        bars, labels=[f"{n} of {total}" for field, n, total in stats], padding=6
    )
    ax.set_xlim(0, 6.3)
    ax.invert_yaxis()
    ax.set_xlabel("Number of fictional reports documenting the field")
    ax.set_title("Can a reader trace the analysis?", loc="left", weight="bold", pad=12)
    ax.spines[:].set_visible(False)
    fig.savefig(ROOT / "results/figures/completeness.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    main()
