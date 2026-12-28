# Hemoglobin disorders · Interpreting two clinical trial endpoints

The 2024 exa-cel reports observed 29 of 30 evaluable participants meeting the severe sickle cell disease endpoint and 32 of 35 meeting the beta-thalassemia endpoint. The clinical questions and observation requirements differ, so the rates should be interpreted separately.

[Frangoul et al., NEJM](https://pubmed.ncbi.nlm.nih.gov/38661449/) · [Locatelli et al., NEJM](https://pubmed.ncbi.nlm.nih.gov/38657265/)

## Reproduce the study

From the repository root on macOS or Linux, run the following in a shell with Python 3.12 available.

```bash
cd examples/hemoglobin-disorders
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py
```

The verifier checks SHA-256 digests, rebuilds in a temporary directory without downloads, compares every result table with numeric tolerance and checks that PNG and SVG files render. To regenerate the working files in this directory, run `python run.py`.

## Inputs and provenance

[Data](data/) · [Input digests](inputs.json) · [Sources and usage terms](sources.json)

2024 publication cutoffs. Different primary endpoints. No participant-level data, no pooled estimate. The included tables contain published aggregate values. Check the counts against the linked papers before adapting the analysis to another cohort.

## 1. Who could be evaluated at publication?

The sickle cell study counted freedom from severe vaso-occlusive crises for at least 12 consecutive months. These painful events reflect impaired blood flow. In transfusion-dependent beta-thalassemia, the study required a weighted average hemoglobin of at least 9 g/dL without red cell transfusions for at least 12 consecutive months. That endpoint combines blood oxygen-carrying capacity with independence from transfusions.

Use the published 2024 counts. Of 44 and 52 infused participants, 30 and 35 entered the respective efficacy analyses. An observation window matters for an endpoint defined by duration. The remaining 14 and 17 people cannot simply be labeled failures.

![Who could be evaluated at publication?](results/figures/denominators.png)

[Open scalable figure](results/figures/denominators.svg)

## 2. How much uncertainty do the percentages hide?

Compute two-sided exact Clopper–Pearson intervals among evaluable participants. The estimates are 96.7% (82.8–99.9%) and 91.4% (76.9–98.2%). Rounding the limits to whole percentages recovers the reported intervals.

Separately, divide successes by all infused participants, then repeat with every unevaluable participant counted as a success. The resulting extremes are 65.9–97.7% and 61.5–94.2%. These are hypothetical bounds, distinct from sampling intervals. Neither calculation estimates comparative efficacy, long-term safety or individual benefit. This exercise uses only aggregate clinical outcomes.

![How much uncertainty do the percentages hide?](results/figures/uncertainty.png)

[Open scalable figure](results/figures/uncertainty.svg)

## Result tables

[outcomes](results/tables/outcomes.tsv)

This educational reanalysis addresses a specific question using public data. It is separate from the original authors’ full analyses and is unsuitable for clinical decisions.
