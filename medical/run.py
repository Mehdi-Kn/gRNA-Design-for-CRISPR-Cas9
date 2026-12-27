"""Aggregate clinical evidence only. No biological design inputs or patient records."""

from charts import (
    DATA,
    figure,
    finish,
    read,
    save,
    verify,
    INK,
    TEAL,
    RUST,
    BLUE,
    GRAY,
    PALE,
    np,
    pd,
)
from scipy.stats import binomtest

verify()
d = read(DATA / "clinical.tsv")
assert d.doi.is_unique and len(d) == 2
assert (d.responders <= d.evaluable).all() and (d.evaluable <= d.infused).all()
d["not_evaluable"] = d.infused - d.evaluable
d["observed_rate"] = d.responders / d.evaluable
d["lower_bound"] = d.responders / d.infused
d["upper_bound"] = (d.responders + d.not_evaluable) / d.infused
ci = [
    binomtest(r.responders, r.evaluable).proportion_ci(0.95, method="exact")
    for r in d.itertuples()
]
d["exact_lower"] = [x.low for x in ci]
d["exact_upper"] = [x.high for x in ci]
assert np.allclose(d.observed_rate, [29 / 30, 32 / 35])
save(d, "outcomes")
src = "Frangoul et al. and Locatelli et al. (2024), NEJM   /   separate endpoints at the publication cutoffs"
labels = ["Sickle cell disease", "Transfusion-dependent\nβ-thalassemia"]
fig = figure(
    "Who contributed to each primary endpoint?",
    "Each bar represents everyone infused in one report. The endpoints differ between trials.",
    10,
    5.4,
)
ax = fig.add_axes([0.26, 0.21, 0.66, 0.48])
left = np.zeros(2)
for n, color, name in [
    (d.responders, TEAL, "Met endpoint"),
    (d.evaluable - d.responders, RUST, "Did not meet"),
    (d.not_evaluable, PALE, "Not evaluable"),
]:
    ax.barh([0, 1], n, left=left, color=color, label=name, height=0.47)
    for i, (a, b) in enumerate(zip(left, n)):
        ax.text(
            a + b / 2,
            i,
            str(b),
            ha="center",
            va="center",
            color=INK if color == PALE else "white",
            weight="bold",
            fontsize=8 if b < 2 else 11,
        )
    left += n
ax.set_yticks([0, 1], labels)
ax.set(xlabel="Participants", ylim=(1.45, -0.45))
ax.legend(
    loc="lower center", bbox_to_anchor=(0.5, 1.03), frameon=False, ncol=3, fontsize=9
)
finish(fig, "denominators", src)
fig = figure(
    "Observed response and sensitivity to missing outcomes",
    "The two intervals answer different questions. No pooled estimate or comparison of efficacy is implied.",
    10.8,
    5.8,
)
ax = fig.add_axes([0.27, 0.20, 0.64, 0.53])
for i, r in enumerate(d.itertuples()):
    ax.plot(
        [100 * r.exact_lower, 100 * r.exact_upper],
        [i - 0.12] * 2,
        color=TEAL,
        lw=2.7,
        label="Exact 95% CI, evaluable" if not i else None,
    )
    ax.scatter(100 * r.observed_rate, i - 0.12, s=60, color=TEAL)
    ax.plot(
        [100 * r.lower_bound, 100 * r.upper_bound],
        [i + 0.12] * 2,
        color=RUST,
        marker="|",
        ms=13,
        lw=2.7,
        label="All infused, extreme bounds" if not i else None,
    )
    ax.text(
        100 * r.exact_lower - 1,
        i - 0.12,
        f"{r.responders}/{r.evaluable}",
        ha="right",
        va="center",
    )
ax.set_yticks([0, 1], labels)
ax.set(
    xlim=(50, 102),
    ylim=(1.45, -0.45),
    xlabel="Percentage meeting the trial-specific endpoint",
)
ax.legend(
    loc="lower center", bbox_to_anchor=(0.5, 1.02), frameon=False, ncol=2, fontsize=9
)
finish(fig, "uncertainty", src)
print(
    d[
        ["observed_rate", "lower_bound", "upper_bound", "exact_lower", "exact_upper"]
    ].to_string(index=False)
)
