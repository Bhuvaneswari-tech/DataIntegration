#Scenario 1 – Healthcare Data (Patient Age Missing)
import pandas as pd
import numpy as np

data = {'PatientID': [101, 102, 103, 104],
        'Age': [45, np.nan, 30, np.nan]}
df = pd.DataFrame(data)

# Fill missing with mean age
df['Age'].fillna(df['Age'].mean(), inplace=True)
print(df)

'''
Healthcare Data (Patient Age Missing)
A hospital dataset has missing values in Age.
Doctors can’t ignore it, so they replace missing Age with the mean age of all patients.
Example: [45, NaN, 30, 60] → [45, 45, 30, 60].
'''