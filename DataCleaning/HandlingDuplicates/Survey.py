#Scenario 3 – Survey Responses

import pandas as pd

data = {'ParticipantID': [1, 2, 2, 3],
        'Response': ['Yes', 'No', 'No', 'Yes']}
df = pd.DataFrame(data)

# Remove duplicates based on ParticipantID
df.drop_duplicates(subset=['ParticipantID'], inplace=True)
print(df)

'''
Survey Responses
In a survey, some participants filled the form twice.
Drop duplicate responses based on ParticipantID.
'''