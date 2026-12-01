import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("employees.csv")

print("Original Dataset:")
print(df)

df = df.dropna(subset=["salary"])

df["department"] = df["department"].astype(str)

print("\nCleaned Dataset:")
print(df)

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average salary")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.2f}",
        ha="center",
        va="bottom"
    )


plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.show()

plt.figure(figsize=(8, 5))

for department, group in df.groupby("department"):
    plt.scatter(
        group["id"],
        group["salary"],
        label="Department " + department,
        s=100
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")


plt.legend(title="Department")

plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.show()


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="0",
    linestyle="-",
    label="Monthly Sales"
)

plt.tittle("Monthly Sales (Jan to Jun)")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.show()

print("\nAll charts created successfully!")
print("All PNG files are saved inside the charts folder.")