# Supervised Learning - House Price Prediction
import numpy as np
from sklearn.linear_model import LinearRegression

# Features: size, bedrooms, location
X = np.array([
    [2000, 3, 1],
    [1500, 2, 1],
    [1800, 3, 0],
    [1200, 2, 0],
    [2500, 4, 1]
])

# Target: price
y = np.array([350000, 250000, 280000, 200000, 450000])

# Train Linear Regression
model = LinearRegression()
model.fit(X, y)

# Predict price for a new house
new_house = np.array([[2200, 3, 1]])
predicted_price = model.predict(new_house)

print("Predicted House Price: $", round(predicted_price[0],2))
print("Intercept (b0):", model.intercept_)
print("Coefficients (size, bedrooms, location):", model.coef_)
