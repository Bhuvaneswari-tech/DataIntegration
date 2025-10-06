#Scenario 1 – Customer Database

import pandas as pd

data = {'CustomerID': [1, 2, 2, 3],
        'Email': ['a@gmail.com', 'b@gmail.com', 'b@gmail.com', 'c@gmail.com']}
df = pd.DataFrame(data)

# Remove duplicates based on Email
df.drop_duplicates(subset=['Email'], inplace=True)
print(df)

'''
Customer Database
A CRM system has duplicate entries for the same customer (same email but multiple rows).
Remove duplicates based on email ID.
'''