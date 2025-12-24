import pandas as pd

# 1️⃣ Read Data (I/O)
emp_df = pd.read_csv("employees.csv")
dept_df = pd.read_csv("departments.csv")

# 2️⃣ Basic Info
print(emp_df.shape)
print(emp_df.info())

# 3️⃣ Data Cleaning
emp_df.drop_duplicates(inplace=True)         # Remove duplicates
emp_df["salary"].fillna(emp_df["salary"].mean(), inplace=True)

# 4️⃣ Type Conversion (Date & Time)
emp_df["joining_date"] = pd.to_datetime(emp_df["joining_date"])
emp_df["year"] = emp_df["joining_date"].dt.year

# 5️⃣ Filtering
high_salary = emp_df[emp_df["salary"] > 35000]

# 6️⃣ String Operations
emp_df["name"] = emp_df["name"].str.upper()

# 7️⃣ New Column (Transformation)
emp_df["annual_salary"] = emp_df["salary"] * 12

# 8️⃣ Sorting
emp_df.sort_values(by="salary", ascending=False, inplace=True)

# 9️⃣ GroupBy & Aggregation
dept_summary = emp_df.groupby("department").agg(
    avg_salary=("salary", "mean"),
    emp_count=("emp_id", "count")
)

# 🔟 Merge (Combining Data)
final_df = emp_df.merge(dept_df, on="department", how="left")

# 1️⃣1️⃣ Pivot Table
pivot = pd.pivot_table(
    emp_df,
    values="salary",
    index="department",
    aggfunc="mean"
)

# 1️⃣2️⃣ Export Data
final_df.to_csv(r"C:\Users\my lap\Desktop\pandas-project\final_employee_report.csv", index=False)

print("\nFinal Data:\n", final_df)
print("\nDepartment Summary:\n", dept_summary)
