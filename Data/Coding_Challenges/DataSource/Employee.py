import pandas as pd
import sqlite3

# CSV Data
csv_data = pd.DataFrame({
    "EmpID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"]
})
csv_data.to_csv("employees.csv", index=False)

# SQLite Database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE department (EmpID INT, Dept TEXT)")
cursor.executemany("INSERT INTO department VALUES (?, ?)", [(1, "HR"), (2, "IT")])
conn.commit()

# Read from CSV
employees = pd.read_csv("employees.csv")

# Read from DB
departments = pd.read_sql("SELECT * FROM department", conn)

# Merge
report = pd.merge(employees, departments, on="EmpID", how="left")
print("Final Employee Report:\n", report)
