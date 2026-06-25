# MLToolkit

A custom Python library for Machine Learning preprocessing, evaluation, and visualization.

## Features

### Preprocessing

- Label Encoding
- One Hot Encoding
- Standard Scaling
- Min-Max Scaling
- Missing Value Handling
- Missing Value Reports
- Variance Threshold Feature Selection
- Correlation Based Feature Selection

### Evaluation

- Accuracy
- Precision
- Recall
- F1 Score
- MAE
- MSE
- RMSE
- R² Score
- Confusion Matrix
- Model Comparison

### Visualization

- Histogram
- Boxplot
- Scatter Plot
- Dataset Summary
- Column Summary

---

## Installation

```bash
pip install -e .
```

---

## Project Structure

```text
mltoolkit/
│
├── preprocessing/
│   ├── encoding.py
│   ├── scaling.py
│   ├── missing_values.py
│   └── feature_selection.py
│
├── evaluation/
│   ├── classification.py
│   ├── regression.py
│   ├── confusion.py
│   └── model_compare.py
│
└── visualization/
    ├── plots.py
    └── reports.py
```

---

## Usage

### Label Encoding

```python
from mltoolkit.preprocessing.encoding import label_encode

import pandas as pd

df = pd.DataFrame({
    "Gender":["Male","Female","Male"]
})

print(label_encode(df,"Gender"))
```

Output:

```text
   Gender
0       1
1       0
2       1
```

---

### Missing Value Report

```python
from mltoolkit.preprocessing.missing_values import missing_report

report = missing_report(df)

print(report)
```

---

### Classification Metrics

```python
from mltoolkit.evaluation.classification import classification_report_plus

results = classification_report_plus(
    y_true,
    y_pred
)

print(results)
```

---

### Dataset Summary

```python
from mltoolkit.visualization.reports import dataset_summary

print(dataset_summary(df))
```

---

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib

---

## Future Enhancements

- Automated EDA Reports
- Feature Engineering Utilities
- Model Explainability Tools
- Hyperparameter Tuning Helpers
- XGBoost Integration

---

## Author

Yasaswi Patati