# Committed Analysis Evidence

These tables were regenerated from the repository's 15-participant dataset with:

```bash
python scripts/run_analysis.py --output-dir production_evidence --skip-plots
```

- `visibility_metrics.csv`: 360 subject, axis, activity, and graph-method rows.
- `permutation_entropy_metrics.csv`: 6,480 subject, axis, activity, and embedding-dimension rows.

The files make the reported feature-analysis results independently inspectable.
They are analytical evidence, not evidence of a deployed activity classifier.
