
#Scenario 4 – IoT Sensor Data (Temperature Missing)
import pandas as pd


data = {'Time': [1, 2, 3, 4, 5],
        'Temperature': [22, None, 23, None, 24]}
df = pd.DataFrame(data)

# Forward fill missing values
df['Temperature'].fillna(method='ffill', inplace=True)
print(df)

'''
IoT Sensor Data (Temperature Missing)
A temperature sensor occasionally fails.
Missing values are filled using forward fill (last recorded temperature).
'''