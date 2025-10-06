#Scenario 4 – University Applications

import pandas as pd

data = {'ApplicationID': [201, 202, 202, 203],
        'Student': ['John', 'Anna', 'Anna', 'Mark']}
df = pd.DataFrame(data)

# Keep first occurrence
df.drop_duplicates(keep='first', inplace=True)
print(df)

'''
University Applications
A student applied twice with the same details.
Keep only the first occurrence.
'''