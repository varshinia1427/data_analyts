# HR Statistical Analysis & Trend Identification – Week 2

This project analyses the cleaned IBM HR Analytics employee dataset using Python.

## Analysis
- Descriptive statistics: mean, median, mode, variance, standard deviation and range.
- Visualisations: age distribution, department counts, monthly income by attrition, age vs income and performance rating counts.
- Correlation analysis: Pearson correlation for numerical variables and Spearman rank correlation for selected performance-related comparisons.
- Inferential tests: Welch's independent-samples t-test for monthly income by attrition and chi-square test for department and attrition.

## Files
- `hr_statistical_analysis.py` – reproducible analysis script.
- `HR_Statistical_Analysis_Report.docx` – report with results and graph explanations.
- `HR_Statistical_Summary.xlsx` – exported statistical tables and test results.
- `HR_Analysis_Graphs/` – generated graphs.
- `requirements.txt` – required Python packages.

## Run
Place `cleaned_hr_data.csv` in the same folder as the script (or in a `datasets` folder), then run:
```bash
python -m pip install -r requirements.txt
python hr_statistical_analysis.py
```

## Note
The dataset is synthetic. Findings are associations within this dataset and do not establish causation.
