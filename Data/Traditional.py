#Example 1: Traditional ETL (Extract → Transform → Load)
from sklearn.impute import SimpleImputer
import numpy as np

from sklearn.linear_model import LinearRegression


raw_data = ["100", "200", "300"]
cleaned_data = [int(x) for x in raw_data]  # manual transform
print(cleaned_data)

#Example 2: AI Auto-Clean (Handling Missing Values)

data = np.array([[1], [np.nan], [3]])
imputer = SimpleImputer(strategy="mean")
print(imputer.fit_transform(data))

#Example 3: Traditional Rule-based Matching
customer1 = {"name": "Anita"}
customer2 = {"name": "ANITA"}

print(customer1["name"].lower() == customer2["name"].lower())

#Example 4: AI Smart Matching
from difflib import SequenceMatcher

name1, name2 = "Anita", "Anitha"
similarity = SequenceMatcher(None, name1, name2).ratio()
print(similarity)

#Example 5: Predictive Data Integration (AI)
X = np.array([[1], [2], [3]])
y = np.array([100, 200, 300])

model = LinearRegression().fit(X, y)
prediction = model.predict([[4]])[0]
print("Predicted sales for day 4:", prediction)
print("Predicted sales for day 4 with round:", round(prediction, 2))
