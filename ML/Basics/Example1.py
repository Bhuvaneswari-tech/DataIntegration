#Predicting House Prices (Regression)
from sklearn.linear_model import LinearRegression
import numpy as np

# Input data: [size, bedrooms, age]
X = np.array([[1000, 3, 10],
              [1500, 4, 5],
              [1200, 3, 15],
              [1800, 4, 7]])

# Output: house prices in $
y = np.array([200000, 300000, 250000, 350000])

# Create model and train
model = LinearRegression()
model.fit(X, y)

# Predict for a new house
new_house = np.array([[1200, 3, 10]])
predicted_price = model.predict(new_house)
print("Predicted house price: $", round(predicted_price[0]))
