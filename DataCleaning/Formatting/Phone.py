#Scenario 2 – Phone Numbers

import pandas as pd

data = {'Phone': ['987-654-3210', '(987)6543210', '9876543210']}
df = pd.DataFrame(data)

# Keep only digits
df['Phone'] = df['Phone'].str.replace(r'\D', '', regex=True)
print(df)
