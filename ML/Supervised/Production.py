# Supervised Learning - Production Cost Prediction
import numpy as np
from sklearn.linear_model import LinearRegression

# Features: raw material, labor hours, energy usage
X = np.array([
    [5000, 120, 300],
    [4000, 100, 250],
    [6000, 140, 350],
    [4500, 110, 280],
    [3500, 90, 220]
])

# Target: total production cost
y = np.array([15000, 12000, 18000, 13500, 11000])

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Predict cost for new production data
new_data = np.array([[5200, 125, 310]])
predicted_cost = model.predict(new_data)

print("Predicted Production Cost: $", round(predicted_cost[0], 2))
print("Intercept (b0):", model.intercept_)
print("Coefficients (Raw Material, Labor, Energy):", model.coef_)
