def find_partial_duplicates(records, key_fields):
    """
    Find duplicates based on specified fields.
    key_fields = list of keys to consider for duplicates
    """
    seen = set()
    duplicates = set()
    
    for record in records:
        key = tuple((k, record[k]) for k in key_fields)
        if key in seen:
            duplicates.add(key)
        else:
            seen.add(key)
    
    return [dict(t) for t in duplicates]

customers = [
    {"name":"Alice","phone":"123"},
    {"name":"Alice","phone":"123"},
    {"name":"Alice","phone":"124"}
]

# Example: detect duplicates based on 'name' only
duplicates_name = find_partial_duplicates(customers, ['name'])
print("Duplicates based on Name:", duplicates_name)
