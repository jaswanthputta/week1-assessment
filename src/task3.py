# =====================================================
# TASK 3: NUMPY, PANDAS AND MATPLOTLIB analysis
# =====================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# Project folder paths

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"

REPORTS_DIR.mkdir(exist_ok=True)


# =====================================================
# PART A: NUMPY
# =====================================================

# Question 1: Create a 4x3 marks array

marks = np.array([
    [80, 75, 90],
    [65, 70, 72],
    [90, 88, 95],
    [55, 60, 58]
])

# Question 2: Print array shape

print("\nShape:")
print(marks.shape)


# Question 3: Student averages using axis=1

student_average = np.mean(marks, axis=1)

print("\nStudent averages:")
print(student_average)


# Question 4: Subject averages using axis=0

subject_average = np.mean(marks, axis=0)

print("\nSubject averages:")
print(subject_average)


# Question 5: Add 5 grace marks using broadcasting

grace_marks = marks + 5

print("\nMarks after adding 5:")
print(grace_marks)


# Question 6: Weighted scores using np.dot()

weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("\nWeighted scores:")
print(weighted_scores)


# =====================================================
# PART B: PANDAS
# =====================================================

# Question 7: Load employees.csv using Pandas

df = pd.read_csv(DATA_DIR / "employees.csv")

print("\nEmployee Data:")
print(df)


# Question 8: Use info(), describe(), loc, iloc and filtering

print("\nData Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:4])

print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])


# Question 9: Create departments.csv

departments = pd.DataFrame({
    "department": [
        "Sales", "HR", "IT", "Finance", "Marketing"
    ],
    "head": [
        "Ravi", "Sita", "Kiran", "Mohan", "Priya"
    ],
    "budget": [
        500000, 300000, 800000, 400000, 250000
    ]
})

departments.to_csv(
    DATA_DIR / "departments.csv",
    index=False
)

print("\ndepartments.csv created successfully")


# Question 10: Create two missing salaries and one duplicate row

dirty_df = df.copy()

dirty_df.loc[0, "salary"] = np.nan
dirty_df.loc[1, "salary"] = np.nan

duplicate_row = dirty_df.iloc[[2]]

dirty_df = pd.concat(
    [dirty_df, duplicate_row],
    ignore_index=True
)

print("\nData with missing values and duplicate:")
print(dirty_df)


# Question 11: Clean the data

median_salary = dirty_df["salary"].median()

dirty_df["salary"] = dirty_df["salary"].fillna(median_salary)

dirty_df = dirty_df.drop_duplicates()

dirty_df["id"] = dirty_df["id"].astype(int)
dirty_df["salary"] = dirty_df["salary"].astype(int)

print("\nCleaned Data:")
print(dirty_df)

dirty_df.to_csv(
    DATA_DIR / "cleaned_employees.csv",
    index=False
)


# =====================================================
# PART C: GROUPBY AND MERGE
# =====================================================

# Question 12: Use groupby().agg()

department_summary = dirty_df.groupby("department").agg(
    headcount=("name", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print("\nDepartment Summary:")
print(department_summary)


# Question 13: Inner join

inner_join = pd.merge(
    department_summary,
    departments,
    on="department",
    how="inner"
)

print("\nInner Join:")
print(inner_join)


# Question 14: Left join

left_join = pd.merge(
    departments,
    department_summary,
    on="department",
    how="left"
)

print("\nLeft Join:")
print(left_join)


# Question 15: Outer join

outer_join = pd.merge(
    department_summary,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOuter Join:")
print(outer_join)


# Question 16: Find departments with no employees

no_employee_departments = outer_join[
    outer_join["headcount"].isna()
]["department"].tolist()

print("\nDepartments with no employees:")
print(no_employee_departments)


# =====================================================
# PART D: MATPLOTLIB
# =====================================================

# Question 17: Bar chart

plt.figure()

plt.bar(
    department_summary["department"],
    department_summary["headcount"],
    label="Employee Count"
)

plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "bar_chart.png")
plt.close()

print("\nBar chart saved successfully")


# Question 18: Histogram

plt.figure()

plt.hist(
    df["salary"],
    bins=5,
    label="Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "histogram.png")
plt.close()

print("Histogram saved successfully")


# Question 19: Scatter plot

plt.figure()

plt.scatter(
    df["id"],
    df["salary"],
    label="Employee Salary"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "scatter_plot.png")
plt.close()

print("Scatter plot saved successfully")


# Question 20: Line chart

plt.figure()

plt.plot(
    df["name"],
    df["salary"],
    marker="o",
    label="Salary"
)

plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "line_chart.png")
plt.close()

print("Line chart saved successfully")


# =====================================================
# CHART INSIGHTS
# =====================================================

print("\nChart Insights:")

print("1. Bar chart compares employee counts by department.")
print("2. Histogram shows the distribution of employee salaries.")
print("3. Scatter plot compares employee IDs with salaries.")
print("4. Line chart compares salaries across employees.")

print("\nTask 3 completed successfully!")
