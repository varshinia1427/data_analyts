import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.stats import ttest_ind, chi2_contingency

df = pd.read_csv("cleaned_hr_data.csv")

print("DATASET SHAPE:", df.shape)
print(df.head())

print("\nDESCRIPTIVE STATISTICS")
print(df.describe())


numeric = df.select_dtypes(include="number")

summary = numeric.describe().T
summary["Median"] = numeric.median()
summary["Mode"] = numeric.mode().iloc[0]
summary["Variance"] = numeric.var()
summary["Range"] = numeric.max() - numeric.min()

print("\nSTATISTICAL SUMMARY")
print(summary)

correlation = numeric.corr()

print("\nCORRELATION MATRIX")
print(correlation)

Path("HR_Analysis_Graphs").mkdir(exist_ok=True)

plt.figure()
df["Age"].hist(bins=15)
plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Employees")
plt.savefig("HR_Analysis_Graphs/age_distribution.png")
plt.close()

plt.figure()
df["Department"].value_counts().plot(kind="bar")
plt.title("Employees by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("HR_Analysis_Graphs/department_counts.png")
plt.close()

plt.figure()
df.boxplot(column="MonthlyIncome")
plt.title("Monthly Income Distribution")
plt.savefig("HR_Analysis_Graphs/monthly_income_boxplot.png")
plt.close()

plt.figure()
plt.scatter(df["Age"], df["MonthlyIncome"])
plt.title("Age vs Monthly Income")
plt.xlabel("Age")
plt.ylabel("Monthly Income")
plt.savefig("HR_Analysis_Graphs/age_vs_income.png")
plt.close()


yes = df[df["Attrition"] == "Yes"]["MonthlyIncome"]
no = df[df["Attrition"] == "No"]["MonthlyIncome"]

t_stat, p_value = ttest_ind(yes, no, equal_var=False)

print("\nWELCH T-TEST")
print("T Statistic:", t_stat)
print("P Value:", p_value)

department_table = pd.crosstab(
    df["Department"], df["Attrition"]
)

chi_stat, chi_p, dof, expected = chi2_contingency(
    department_table
)

print("\nCHI-SQUARE TEST")
print("Chi-square:", chi_stat)
print("P Value:", chi_p)

with pd.ExcelWriter("HR_Statistical_Summary.xlsx") as writer:
    summary.to_excel(writer, sheet_name="Descriptive Statistics")
    correlation.to_excel(writer, sheet_name="Correlation")
    department_table.to_excel(writer, sheet_name="Department Attrition")

    pd.DataFrame({
        "Test": ["Welch T-Test", "Chi-Square Test"],
        "Statistic": [t_stat, chi_stat],
        "P Value": [p_value, chi_p]
    }).to_excel(writer, sheet_name="Inferential Tests", index=False)

print("\nSTATISTICAL ANALYSIS COMPLETED!")