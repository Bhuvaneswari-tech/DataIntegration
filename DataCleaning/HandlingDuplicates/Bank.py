#Scenario 5 – Bank Transactions

import pandas as pd

data = {'TxnID': [1001, 1002, 1002, 1003],
        'Amount': [1000, 500, 500, 200]}
df = pd.DataFrame(data)

# Remove duplicates
df.drop_duplicates(inplace=True)
print(df)

'''
Bank Transactions
Duplicate records in transaction history due to retry errors.
Remove duplicates but ensure transaction timestamp is unique.
'''