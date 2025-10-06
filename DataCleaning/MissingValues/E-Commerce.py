#Scenario 2 – E-commerce Orders (City Missing)
import pandas as pd

data = {'OrderID': [1, 2, 3, 4],
        'City': ['Chennai', 'Delhi', None, 'Delhi']}
df = pd.DataFrame(data)

# Fill missing with most frequent (mode)
df['City'].fillna(df['City'].mode()[0], inplace=True)
print(df)

'''
E-commerce Orders (City Missing)
An online store has missing City for some orders.
Instead of deleting, they fill it with the most frequent city (mode) from past orders.
'''