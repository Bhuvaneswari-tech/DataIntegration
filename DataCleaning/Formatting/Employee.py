#Scenario 1 – Employee Names

import pandas as pd

data = {'Name': ['  John  ', 'Anna ', ' Mike']}
df = pd.DataFrame(data)

# Remove extra spaces
df['Name'] = df['Name'].str.strip()
print(df)
