import pandas as pd
import numpy as np

df = pd.read_csv("employees.csv")

print("ORIGINAL DATA")
print(df.head())


before_rows = len(df)

before_missing = df.isnull().sum().sum()

before_duplicates = df.duplicated().sum()

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print("Rows:", len(df))


df["name_missing"] = df["name"].isnull()
df["name"] = df["name"].fillna("unknown")

df["department"] = df["department"].fillna(
    df["department"].mode()[0]
)


df["salary"] = pd.to_numeric(
    df["salary"], errors="coerce"
)
df["salary"] = df["salary"].fillna(
    df["salary"].median()
)

df["age"] = pd.to_numeric(
    df["age"], errors="coerce"
)

df["age"] = df["age"].fillna(
    df["age"].median()
)

df["joining_date"] = pd.to_datetime(
    df["joining_date"], errors="coerce"
)
df["joining_date_missing"] = df["joining_date"].isnull()

df["joining_date"] = df["joining_date"].fillna(
    df["joining_date"].mode()[0]
)

df["city"] = df["city"].fillna(
    df["city"].mode()[0]
)

df["id"] = df["id"].astype(int)

df["salary"] = df["salary"].astype(float)

df["age"] = df["age"].astype(int)

df["department"] = df["department"].astype("category")

df["joining_date"] = pd.to_datetime(df["joining_date"])

print("\nDATA TYPES:")
print(df.dtypes)

df["name"] = df["name"].str.strip().str.title()

df["department"] = (
df["department"].astype("string")
.str.strip()
.str.title()
.astype("category")
)

df["city"] = df["city"].str.strip().str.title()

print("\nSTANDARDISED TEXT:")
print(df.head())


for column in ["salary", "age"]:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 -Q1

    lower_limit = Q1 - 1.5 * IQR

    upper_limit = Q3 + 1.5 * IQR

    df[column + "_outlier"] = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

    print(f"\nOutliers in {column}:")
    print(df[df[column + "_outlier"]][["name", column]])


    after_rows = len(df)
    after_missing = df.isnull().sum().sum()
    after_duplicates = df.duplicates().sum()

    summary = pd.DataFrame({
        "Metric": ["Rows", "Missing Values", "Duplicates"],
        "Before": [
            before_rows,
            before_missing,
            before_duplicates
        ],

        "After": [
            after_rows,
            after_missing,
            after_duplicates
        ]
    })

    print("\n========== BEFORE / AFTER SUMMARY ==========")
    print(summary.to_string(index=False))

    df.to_csv("clean_data.csv", index=False)

    print("/nCleaned file saved successfully!")

    print("File Name: clean_data.csv")

    print("\nFINAL CLEANED DATA:")
    print(df.head())