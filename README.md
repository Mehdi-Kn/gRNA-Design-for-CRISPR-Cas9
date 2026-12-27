# gRNA Analysis for CRISPR-Cas9

## Hemoglobin disorders · Interpreting two clinical trial endpoints

The 2024 exa-cel reports observed 29 of 30 evaluable participants meeting the severe sickle cell disease endpoint and 32 of 35 meeting the beta-thalassemia endpoint. The clinical questions and observation requirements differ, so the rates should be interpreted separately.

[Study walkthrough and reproduction instructions](medical/README.md) · [Data](medical/data/) · [Results](medical/results/tables/)

![Who could be evaluated at publication?](medical/results/figures/denominators.png)

---

## Additional teaching material

## Reproducibility check for software reports

This standalone example audits **six fictional reports**. It reads documentation flags only. It does not run the original biological analysis or evaluate its predictions.

![Five reports record a software version and two include a checksum.](results/figures/completeness.png)

Five of six reports include a software version. Only two record an input checksum. A version string alone cannot show whether two runs used the same input. Field presence also cannot establish that the recorded information is accurate.

**Try it.** Which reports document all four fields? Compare the row totals in the [fixture](data/example/reports.csv) with the column totals in the [summary](results/tables/completeness.tsv).

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m pip install -r requirements.txt
python report_audit.py
python -m unittest discover -s tests
```

Matplotlib is used for this figure only. The original project below is separate from this check.

## Overview
This project provides a Python-based tool for designing and evaluating guide RNAs (gRNAs) for use in CRISPR-Cas9 gene editing. The tool analyzes gRNAs for their potential efficiency, secondary structure, and off-target effects. This pipeline can be applied to any gene of interest.

## Features
- **gRNA Design**: Identifies potential gRNA sequences targeting specific regions of a gene.
- **Efficiency Prediction**: Evaluates gRNA efficiency based on GC content and sequence motifs.
- **Secondary Structure Analysis**: Detects potential secondary structures (e.g., hairpins) within gRNAs.
- **Off-Target Analysis**: Identifies potential off-target sites within a given sequence.

## Requirements
- Python 3.x
- No additional packages required (standard Python library is sufficient).

## Usage
1. Place your gene sequence in a FASTA file inside the `data/` directory.
2. Modify the script to point to your gene sequence file.
3. Run the script using Python.

## Example
```bash
python gRNA_analysis.py
