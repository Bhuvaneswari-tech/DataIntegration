#Scenario 3 – Financial Transactions (Income Missing)
import pandas as pd

data = {'CustomerID': [1, 2, 3, 4],
        'Income': [30000, None, 60000, 120000]}
df = pd.DataFrame(data)

# Fill missing with median
df['Income'].fillna(df['Income'].median(), inplace=True)
print(df)

'''
Financial Transactions (Income Missing)
Some bank customers didn't declare Income.
Since income data is skewed, missing values are replaced with median income.
'''