from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind, chi2_contingency, spearmanr

BASE = Path(__file__).resolve().parent
candidates = [BASE/"cleaned_hr_data.csv", BASE/"datasets"/"cleaned_hr_data.csv"]
data_file = next((p for p in candidates if p.exists()), None)
if data_file is None:
    raise FileNotFoundError("Place cleaned_hr_data.csv beside this script or in datasets/")

df = pd.read_csv(data_file)
print("Dataset shape:", df.shape)
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))

numeric = df.select_dtypes(include="number")
desc = numeric.describe().T
desc["Median"] = numeric.median()
desc["Mode"] = numeric.mode().iloc[0]
desc["Variance"] = numeric.var()
desc["Range"] = numeric.max() - numeric.min()
corr = numeric.corr()

yes = df.loc[df["Attrition"].astype(str).str.lower()=="yes", "MonthlyIncome"].dropna()
no = df.loc[df["Attrition"].astype(str).str.lower()=="no", "MonthlyIncome"].dropna()
tres = ttest_ind(yes, no, equal_var=False)
dept = pd.crosstab(df["Department"], df["Attrition"])
chi = chi2_contingency(dept)

perf_rows = []
for col in ["PercentSalaryHike","JobSatisfaction","JobInvolvement",
            "TrainingTimesLastYear","YearsAtCompany","TotalWorkingYears"]:
    rho, p = spearmanr(df["PerformanceRating"], df[col], nan_policy="omit")
    perf_rows.append({"Variable": col, "Spearman_rho": rho, "P_value": p})

out = BASE / "HR_Analysis_Graphs"
out.mkdir(exist_ok=True)
plots = [
    ("age_distribution.png", lambda: df["Age"].hist(bins=15), "Employee Age Distribution", "Age", "Employees"),
    ("department_counts.png", lambda: df["Department"].value_counts().plot(kind="bar"), "Employees by Department", "Department", "Employees"),
]
for filename, draw, title, xlabel, ylabel in plots:
    plt.figure(); draw(); plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel)
    plt.tight_layout(); plt.savefig(out/filename); plt.close()

plt.figure(); df.boxplot(column="MonthlyIncome", by="Attrition")
plt.title("Monthly Income by Attrition"); plt.suptitle("")
plt.xlabel("Attrition"); plt.ylabel("Monthly Income"); plt.tight_layout()
plt.savefig(out/"income_by_attrition_boxplot.png"); plt.close()

plt.figure(); plt.scatter(df["Age"], df["MonthlyIncome"], alpha=.45)
plt.title("Age vs Monthly Income"); plt.xlabel("Age"); plt.ylabel("Monthly Income")
plt.tight_layout(); plt.savefig(out/"age_vs_income_scatter.png"); plt.close()

plt.figure(); df["PerformanceRating"].value_counts().sort_index().plot(kind="bar")
plt.title("Performance Rating Frequency"); plt.xlabel("Performance Rating"); plt.ylabel("Employees")
plt.tight_layout(); plt.savefig(out/"performance_rating_counts.png"); plt.close()

with pd.ExcelWriter(BASE/"HR_Statistical_Summary.xlsx", engine="openpyxl") as writer:
    desc.to_excel(writer, sheet_name="Descriptive Statistics")
    corr.to_excel(writer, sheet_name="Correlation Matrix")
    dept.to_excel(writer, sheet_name="Department Attrition")
    pd.DataFrame(perf_rows).to_excel(writer, sheet_name="Performance Correlations", index=False)
    pd.DataFrame([
        {"Test":"Welch t-test: income by attrition","Statistic":tres.statistic,"P_value":tres.pvalue},
        {"Test":"Chi-square: department by attrition","Statistic":chi.statistic,"P_value":chi.pvalue}
    ]).to_excel(writer, sheet_name="Inferential Tests", index=False)

print("Welch t-test:", tres)
print("Chi-square test:", chi)
print("Analysis complete. Excel and graph outputs saved.")
