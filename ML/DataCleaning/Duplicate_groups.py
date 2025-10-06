import pandas as pd

# Step 1: Create the dataset
data = {
    'Name': ['Alice', 'Bob', 'Alice', 'Priya', 'Bob'],
    'Age': [25, 30, 25, 28, 30],
    'Email': ['a@mail.com', 'b@mail.com', 'a@mail.com', 'c@mail.com', 'b@mail.com']
}

df = pd.DataFrame(data)
print("Original Dataset:")
print(df)

# Step 2: Detect duplicate rows
# keep=False marks all occurrences of duplicates as True
duplicates = df.duplicated(keep=False)
print("\nDuplicate Rows (True = duplicate):")
print(duplicates)

# Step 3: Get indices of duplicate rows
duplicate_indices = df[duplicates].index.tolist()
print("\nIndices of duplicate rows:", duplicate_indices)

# Step 4: Group duplicates together for clarity
duplicate_groups = df[df.duplicated(keep='first')].copy()
for idx in duplicate_groups.index:
    # Find rows identical to this one
    match = df[df.eq(df.loc[idx]).all(axis=1)].index.tolist()
    print(f"Row {match[0]+1} & Row {match[1]+1} are duplicates")
