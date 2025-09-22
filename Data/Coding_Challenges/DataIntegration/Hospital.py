import pandas as pd

# Patient Info
patients = pd.DataFrame({
    "PatientID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"]
})

# Test Results (Bob missing)
tests = pd.DataFrame({
    "PatientID": [1, 3],
    "Result": ["Positive", "Negative"]
})

# Merge and fill missing
report = pd.merge(patients, tests, on="PatientID", how="left")
#print(report)
report["Result"] = report["Result"].fillna("Pending")

print("Integrated Patient Report:\n", report)
