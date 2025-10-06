# Easy Duplicate Detection Examples

# Function to find duplicates in a list
def find_duplicates(input_list):
    """
    This function takes a list as input and returns a list of duplicates.
    """
    seen = set()          # To store unique items we have seen
    duplicates = set()    # To store items that are duplicates

    # Iterate through each item in the input list
    for item in input_list:
        if item in seen:
            # If item already seen, it's a duplicate
            duplicates.add(item)
        else:
            # If item not seen before, add it to 'seen'
            seen.add(item)

    # Convert set to list for final output
    return list(duplicates)

# -------------------------------
# Test Cases
# -------------------------------

examples = {
    "Duplicate Names": ["Alice", "Bob", "Alice", "Charlie", "Bob"],
    "Duplicate Emails": ["a@mail.com", "b@mail.com", "c@mail.com", "a@mail.com", "b@mail.com"],
    "Duplicate Product IDs": [101, 102, 103, 102, 104, 101],
    "Duplicate Phone Numbers": ["12345", "67890", "12345", "54321", "67890"],
    "Duplicate Transaction IDs": [5001, 5002, 5003, 5001, 5004]
}

# Loop through each example and find duplicates
for key, value in examples.items():
    duplicates = find_duplicates(value)
    print(f"{key} → Duplicates: {duplicates}")
