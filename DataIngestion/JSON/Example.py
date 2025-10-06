#Example 1: Read CSV File

import pandas as pd

# Create CSV file
data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
df = pd.DataFrame(data)
df.to_csv("people.csv", index=False)

# Read CSV
csv_data = pd.read_csv("people.csv")
print(csv_data)
