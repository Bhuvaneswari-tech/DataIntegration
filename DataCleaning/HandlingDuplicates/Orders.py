#Scenario 2 – Online Orders
import pandas as pd

data = {'OrderID': [101, 102, 102, 103],
        'Amount': [500, 700, 1000, 800]}
df = pd.DataFrame(data)

# Keep last occurrence of each order
df.drop_duplicates(subset=['OrderID'], keep='last', inplace=True)
print(df)

'''
Online Orders
Order data may have the same order ID entered twice due to system error.
Keep the latest entry only.
'''