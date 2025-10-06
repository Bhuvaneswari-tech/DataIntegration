import pandas as pd

# Sample input data
data = [
    {"order": 1, "product": "A"},
    {"order": 1, "product": "A"},
    {"order": 2, "product": "B"}
]

# Convert to DataFrame
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Detect duplicates based on multiple columns
duplicates = df[df.duplicated(subset=['order', 'product'], keep=False)]
print("\nDuplicate rows:")
print(duplicates)

# Get unique duplicate entries
unique_duplicates = duplicates.drop_duplicates(subset=['order', 'product'])
print("\nUnique duplicate rows:")
print(unique_duplicates)

# Convert to JSON
duplicate_json = unique_duplicates.to_dict(orient='records')
print("\nDuplicate →", duplicate_json)
