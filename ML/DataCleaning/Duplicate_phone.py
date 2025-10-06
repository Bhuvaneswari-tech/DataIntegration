# Function to find duplicate dictionaries
def find_duplicate_dicts(records):
    """
    This function finds duplicates in a list of dictionaries
    and returns a list of dictionaries that are duplicates.
    """
    seen = set()        # Stores unique items as tuples
    duplicates = set()  # Stores duplicates as tuples

    # Iterate through each dictionary
    for record in records:
        # Convert dictionary to a tuple of items (hashable)
        record_tuple = tuple(record.items())
        
        if record_tuple in seen:
            # If tuple already seen, it's a duplicate
            duplicates.add(record_tuple)
        else:
            # Add to seen
            seen.add(record_tuple)
    
    # Convert tuple back to dictionary
    return [dict(t) for t in duplicates]

# -------------------------------
# Test Case
# -------------------------------
customers = [
    {"name":"Alice","phone":"123"},
    {"name":"Alice","phone":"123"},
    {"name":"Alice","phone":"124"}
]

duplicates = find_duplicate_dicts(customers)
print("Duplicate Records:", duplicates)
