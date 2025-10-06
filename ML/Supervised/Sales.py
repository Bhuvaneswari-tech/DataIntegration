# Supervised Learning - Sales Prediction
import numpy as np
from sklearn.linear_model import LinearRegression

# Features: TV, Social Media, Print
X = np.array([
    [50, 20, 10],
    [40, 15, 8],
    [30, 10, 5],
    [60, 25, 12],
    [20, 5, 2]
])

# Target: Sales
y = np.array([500, 420, 350, 600, 250])

# Train multiple linear regression
model = LinearRegression()
model.fit(X, y)

# Predict sales for new advertising spend
new_campaign = np.array([[55, 22, 11]])
predicted_sales = model.predict(new_campaign)

print("Predicted Sales: $", round(predicted_sales[0], 2))
print("Intercept (b0):", model.intercept_)
print("Coefficients (TV, Social Media, Print):", model.coef_)
