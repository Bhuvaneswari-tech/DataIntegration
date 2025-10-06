# Supervised Learning Example - Stock Price Prediction
import numpy as np
from sklearn.linear_model import LinearRegression

# Input features: [earnings, interest rate, inflation, prev price]
X = np.array([
    [50, 2, 3, 120],   # Example 1
    [60, 2, 2, 130],   # Example 2
    [55, 3, 3, 125],   # Example 3
    [65, 2, 2, 140],   # Example 4
])

# Output labels: stock price
y = np.array([130, 150, 140, 160])

# Create and train model
model = LinearRegression()
model.fit(X, y)

# Predict for a new company situation
new_data = np.array([[58, 2, 2, 135]])  # Example input
predicted_price = model.predict(new_data)

print("Predicted Stock Price = $", round(predicted_price[0], 2))
