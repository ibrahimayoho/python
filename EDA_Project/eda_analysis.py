import pandas as pd

df = pd.read_csv("employees.csv")


print("EXPLORATORY DATA ANALYSIS")
print("=========================")

print("\nFirst 5 Rows:")
print(df.head())

print("\n1. SUMMARY STATISTICS")
print("=====================")

numeric_columns= [
    "age",
    "salary",
    "experience_years",
    "performance_score"
]

summary = df[numeric_columns].agg(
    ["mean", "median", "min", "max", "std"]
)

print(summary.round(2))

print("\n2. DEPARTMENT-WISE ANALYSIS")
print("=========================")

department_analysis = df.groupby("department").agg(
    employee_count=("employee_id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max"),
    average_age=("age", "mean")
)

print(department_analysis.round(2))

print("\nCITY=WISE ANALYSIS")
print("==================")

city_analysis = df.groupby("city").agg(
    employee_count=("employee_id", "count"),
    average_salary=("salary", "mean"),
    average_experience=("experience_years", "mean")
)

print(city_analysis.round(2))

print("\n3.CORRELATION ANALYSIS")
print("=======================")

correlation = df[numeric_columns].corr()

print("\nCorrelation Matrix:")
print(correlation.round(2))

correlation_pairs = correlation.where(
    pd.DataFrame(
        True,
        index=correlation.index,
        columns=correlation.columns
    ).where(
        pd.DataFrame(
            [[i < j for j in range(len(correlation.columns))]
             for i in range(len(correlation.columns))],
             index=correlation.index,
             columns=correlation.columns
        )
    )
).stack().reset_index()

correlation_pairs.columns = [
    "column 1",
    "column 2",
    "correlation"
]

top_3 = correlation_pairs.reindex(
    correlation_pairs["Correlation"].abs()
    .sort_values(ascending=False).index
).head(3)

print("\nTop 3 Correlation Relationships:")
print(top_3.to_string(index=False))

print("\n4. BUSINESS QUESTIONS")
print("=====================")

average_salary = df.groupby("department")["salary"].mean()

highest_department = average_salary.idmax()

print("/nQ1. Which department has the highest averge salary?")
print(
    highest_department,
    "with average salary:",
    round(average_salary.max(), 2)
)

city_counts = df["city"].value_counts()

print("\nQ2. which city has the most employees?")
print(
    city_counts.idxmax(),
    "with",
    city_counts.max(),
    "employees"
)

print("\nQ3. What is the overall average salary?")
print("Average Salary:", round(df["salary"].mean(),2))

print("\nQ4. What is the highest salary?")
print("Highest Salary:", df["salary"].max())

high_performers = df[
    df["performance_score"] >= 8
]

print("\nQ5. How many employees have performance score >=8?")
print("High Performers:", len(high_performers))

print("\n5. DEPARTMENT BUDGET MERGE")
print("==========================")

budget_data = {
    "department": [
        "sales",
        "HR",
        "IT",
        "Finance"
    ],
    "annual_budget": [
        500000,
        300000,
        800000,
        600000
    ]
}

budget_df = pd.DataFrame(budget_data)

merge_df = pd.merge(
    df,
    budget_df,
    on="department",
    how="left"
)

print("\nMerged Employee and Budget Data:")
print(
    merge_df[
        ["name", "department", "salary", "annual_budget"]
    ].to_string(index=False)
)

merge_df.to_csv("eda_result.csv", index=False)

print("\nAnalysis completed successfully!")
print("saved file: eda_result.csv")