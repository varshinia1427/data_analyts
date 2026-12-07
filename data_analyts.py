import pandas as pd


df = pd.read_csv("dataset/WA_Fn-UseC_-HR-Employee-Attrition.csv")


print("FIRST FIVE RECORDS:")
print(df.head())


print("\nDATASET INFORMATION:")
print(df.info())


print("\nDATASET SHAPE:")
print(df.shape)
print("\nMISSING VALUES:")
print(df.isnull().sum())


print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\n===== HR DATA VALIDATION =====")

print("Total employees:", len(df))


print("Unique employee IDs:", df["EmployeeNumber"].nunique())


print("Duplicate employee IDs:", df["EmployeeNumber"].duplicated().sum())


print("Minimum age:", df["Age"].min())
print("Maximum age:", df["Age"].max())


print("\nDepartment details:")
print(df["Department"].value_counts())


print("\nMonthly income summary:")
print(df["MonthlyIncome"].describe())


print("\nRemaining missing values:", df.isnull().sum().sum())

print("\n===== VALIDATION COMPLETED =====")



print("\nHR DATA CLEANING SUMMARY")
print("--------------------------")


print("Total employee records:", len(df))


print("Unique employee IDs:", df["EmployeeNumber"].nunique())


print("Repeated employee IDs:",
      df["EmployeeNumber"].duplicated().sum())


print("\nEmployee Age Details:")
print("Minimum age:", df["Age"].min())
print("Maximum age:", df["Age"].max())
print("Average age:", round(df["Age"].mean(), 2))

print("\nDepartment-wise Employee Count:")
print(df["Department"].value_counts())

print("\nMonthly Salary Details:")
print(df["MonthlyIncome"].describe())


print("\nMissing Values:")
print(df.isnull().sum())


print("\nDuplicate Rows:", df.duplicated().sum())

print("\nHR data checking completed successfully.")