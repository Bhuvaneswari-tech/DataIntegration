import pandas as pd
#Example 3: Read JSON

# Create JSON file
data = {"Employee": ["Alice", "Bob"], "Dept": ["HR", "IT"]}
df = pd.DataFrame(data)
df.to_json("employees.json", orient="records")

# Read JSON
json_data = pd.read_json("employees.json")
print(json_data)
