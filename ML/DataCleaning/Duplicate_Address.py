import pandas as pd

# Sample input data
data = [
    {"street": "123 Main", "city": "NY"},
    {"street": "123 Main", "city": "NY"},
    {"street": "124 Main", "city": "NY"}
]

# Convert to DataFrame
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Detect duplicates based on multiple columns
duplicates = df[df.duplicated(subset=['street', 'city'], keep=False)]
print("\nDuplicate rows:")
print(duplicates)

# Get unique duplicate entries
unique_duplicates = duplicates.drop_duplicates(subset=['street', 'city'])
print("\nUnique duplicate addresses:")
print(unique_duplicates)

# Convert to JSON-like format
duplicate_json = unique_duplicates.to_dict(orient='records')
print("\nDuplicate →", duplicate_json)
