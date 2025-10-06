#Scenario 5 – Student Grades (Exam Score Missing)
import pandas as pd

data = {'Student': ['A', 'B', 'C', 'D'],
        'ExamScore': [85, None, None, 92]}
df = pd.DataFrame(data)

# Drop rows with missing values
df.dropna(inplace=True)
print(df)

'''
Student Grades (Exam Score Missing)
A student dataset has missing Exam Scores.
If too many values are missing, rows are dropped to avoid bias in analysis.
'''