# Report completeness

## Reproducibility check for software reports

This standalone example audits **six fictional reports**. It reads documentation flags only. It does not run the original biological analysis or evaluate its predictions.

![Five reports record a software version and two include a checksum.](results/figures/completeness.png)

Five of six reports include a software version. Only two record an input checksum. A version string alone cannot show whether two runs used the same input. Field presence also cannot establish that the recorded information is accurate.

**Try it.** Which reports document all four fields? Compare the row totals in the [fixture](data/reports.csv) with the column totals in the [summary](results/tables/completeness.tsv).

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
cd examples/report-completeness
python -m pip install -r requirements.txt
python report_audit.py
python -m unittest discover -s tests
```
