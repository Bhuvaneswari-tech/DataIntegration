import pandas as pd

#Example 1: Merging Student & Marks Data
students = pd.DataFrame({"id": [1, 2], "name": ["Anita", "Rahul"]})
marks = pd.DataFrame({"id": [1, 2], "marks": [88, 92]})

merged = pd.merge(students, marks, on="id")
print(merged)

#Example 2: Concatenating Multiple Files
df1 = pd.DataFrame({"City": ["Delhi", "Mumbai"], "Sales": [200, 300]})
df2 = pd.DataFrame({"City": ["Chennai", "Bangalore"], "Sales": [250, 150]})

all_data = pd.concat([df1, df2])
print(all_data)

#Example 3: Joining Database & API Data
db_data = pd.DataFrame({"id": [1, 2], "name": ["Laptop", "Phone"]})
api_data = pd.DataFrame({"id": [1, 2], "reviews": ["Good", "Excellent"]})

final = pd.merge(db_data, api_data, on="id")
print(final)

#Example 5: Real-time Integration (Simulation)
import time

sales = []
for i in range(3):
    new_sale = {"order_id": i+1, "amount": 100*(i+1)}
    sales.append(new_sale)
    print("Integrated:", sales)
    time.sleep(1)
