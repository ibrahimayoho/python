import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("\n========== NUMPY ARRAY ==========")
marks = np.array([
    [80, 75, 90],
    [85, 90, 80],
    [70, 65, 75],
    [95, 85, 90]
])

print("Marks Array:")
print(marks)
print("Shape:", marks.shape)

student_avg = np.mean(marks, axis=1)
print("Student averages:", student_avg)

subject_avg = np.mean(marks, axis=0)
print("Subject averages:", subject_avg)

grace_marks = marks + 5
print("Marks after adding 5 grace marks:")
print(grace_marks)

weights = np.array([0.5, 0.3, 0.2])
weighted_scores = np.dot(grace_marks, weights)
print("Weighted scores:", weighted_scores)

print("\n========== PANDAS BASICS ==========")
df = pd.read_csv("employees.csv")

print("\nOriginal Employee Data:")
print(df)

print("\nDataFrame Info:")
df.info()

print("\nDescribe:")
print(df.describe())

print("\nLOC - First employee:")
print(df.loc[0])

print("\nILOC - First 3 rows:")
print(df.iloc[0:3])

print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])

print("\n========== DATA CLEANING ==========")
print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows before cleaning:")
print(df.duplicated().sum())

df["id"] = pd.to_numeric(df["id"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df["experience"] = pd.to_numeric(df["experience"], errors="coerce")
df["department"] = df["department"].str.strip().str.title()

median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)
df["experience"] = df["experience"].fillna(0)

df = df.dropna(subset=["id"]).drop_duplicates().copy()

df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(float)
df["experience"] = df["experience"].astype(int)

print("\nCleaned Employee Data:")
print(df)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())

print("\nRows after cleaning:", len(df))
df.to_csv("cleaned_employees.csv", index=False)

print("\n========== GROUPBY AND MERGE ==========")
departments = pd.read_csv("departments.csv")
departments["department"] = departments["department"].str.strip().str.title()

summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print("\nDepartment Summary:")
print(summary.to_string(index=False))

print("\nHeadcount:")
for _, row in summary.iterrows():
    print(f'{row["department"]}: {row["headcount"]}')

inner_join = pd.merge(departments, summary, on="department", how="inner")
print("\nINNER JOIN:")
print(inner_join.to_string(index=False))

left_join = pd.merge(departments, summary, on="department", how="left")
print("\nLEFT JOIN:")
print(left_join.to_string(index=False))

outer_join = pd.merge(departments, summary, on="department", how="outer", indicator=True)
print("\nOUTER JOIN:")
print(outer_join.to_string(index=False))

no_employees = outer_join.loc[outer_join["_merge"] == "left_only", "department"]
print("\nDepartment with no employees:")
for department in no_employees:
    print(department)

print("\n========== DATA VISUALIZATION ==========")
os.makedirs("charts", exist_ok=True)

plt.figure(figsize=(8, 5))
plt.bar(summary["department"], summary["headcount"], label="Employee Count")
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.close()
print("Bar chart saved: charts/bar_chart.png")
print("Insight: IT has the highest employee headcount.")

plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, edgecolor="black", label="Salary Distribution")
plt.title("Employees Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.close()
print("Histogram saved: charts/histogram.png")
print("Insight: The histogram shows how employee salaries are distributed.")

plt.figure(figsize=(8, 5))
plt.scatter(df["experience"], df["salary"], label="Employees")
plt.title("Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.close()
print("Scatter plot saved: charts/scatter_plot.png")
print("Insights: Employees with more experience generally have higher salaries in this sample.")

line_data = df.sort_values("experience")
plt.figure(figsize=(8, 5))
plt.plot(line_data["experience"], line_data["salary"], marker="o", label="Employee Salary")
plt.title("Experience and Salary Trend")
plt.xlabel("Experience (years)")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.close()
print("Line chart saved: charts/line_chart.png")
print("Insight: The line chart displays salary changes across experience levels.")
