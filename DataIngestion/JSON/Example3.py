#Example 4: Nested JSON Parsing

import json

data = '{"student": {"name": "Alice", "marks": {"math": 90, "science": 85}}}'
parsed = json.loads(data)

print("Student Name:", parsed["student"]["name"])
print("Math Marks:", parsed["student"]["marks"]["math"])
