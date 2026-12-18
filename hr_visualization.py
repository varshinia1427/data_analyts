import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import plotly.express as px


os.makedirs("visualization_outputs", exist_ok=True)

df = pd.read_csv("cleaned_hr_data.csv")

print("DATASET LOADED SUCCESSFULLY")
print("Dataset Shape:", df.shape)

sns.set_theme(style="whitegrid")

plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="Attrition")

plt.title("Employee Attrition Distribution")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")

plt.savefig(
    "visualization_outputs/attrition_distribution.png"
)
plt.close()


plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Department",
    hue="Department",
    legend=False
)

plt.title("Employee Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.savefig(
    "visualization_outputs/department_distribution.png"
)
plt.close()



plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Age",
    bins=20,
    kde=True
)

plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Employees")

plt.savefig(
    "visualization_outputs/age_distribution.png"
)
plt.close()


plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Attrition",
    y="MonthlyIncome",
    hue="Attrition",
    legend=False
)

plt.title("Monthly Income by Employee Attrition")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")

plt.savefig(
    "visualization_outputs/monthly_income.png"
)
plt.close()


plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="OverTime",
    hue="Attrition"
)

plt.title("Overtime and Employee Attrition")
plt.xlabel("Overtime")
plt.ylabel("Number of Employees")
plt.legend(title="Attrition")

plt.savefig(
    "visualization_outputs/overtime_attrition.png"
)
plt.close()



department_data = (
    df.groupby("Department")["Attrition"]
    .value_counts()
    .reset_index(name="Employee_Count")
)

fig = px.bar(
    department_data,
    x="Department",
    y="Employee_Count",
    color="Attrition",
    barmode="group",
    title="Department-wise Employee Attrition",
    labels={
        "Employee_Count": "Number of Employees",
        "Department": "Department"
    }
)

fig.write_html(
    "visualization_outputs/hr_dashboard.html"
)



total_employees = len(df)

attrition_count = (
    df["Attrition"].astype(str).str.strip().str.lower() == "yes"
).sum()

attrition_rate = (
    attrition_count / total_employees
) * 100

average_age = df["Age"].mean()

average_income = df["MonthlyIncome"].mean()

print("\n========== HR KEY METRICS ==========")

print("Total Employees:", total_employees)

print("Employees Left:", attrition_count)

print("Attrition Rate:", round(attrition_rate, 2), "%")

print("Average Employee Age:", round(average_age, 2))

print("Average Monthly Income:", round(average_income, 2))

print("\nAll Visualizations Created Successfully!")