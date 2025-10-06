#Example 5: Convert CSV → JSON

import pandas as pd

csv_data = pd.read_csv("people.csv")
csv_data.to_json("people.json", orient="records")
print("CSV converted to JSON")
