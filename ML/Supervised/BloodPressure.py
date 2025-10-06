# Import necessary libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Sample dataset (for demonstration purposes)
data = {
    'Age': [25, 30, 45, 50, 35, 60],
    'Weight': [55, 70, 80, 90, 65, 85],
    'Cholesterol': [180, 190, 220, 240, 200, 230],
    'SystolicBP': [110, 120, 135, 145, 125, 140]
}

# Convert dictionary to DataFrame
df = pd.DataFrame(data)

# Features (X) and target (y)
X = df[['Age', 'Weight', 'Cholesterol']]
y = df['SystolicBP']

# Split data into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize and train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict on test set
y_pred = model.predict(X_test)

# Evaluate model
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse:.2f}")

# Predict systolic BP for a new patient
new_patient = pd.DataFrame({'Age': [45], 'Weight': [80], 'Cholesterol': [220]})
predicted_bp = model.predict(new_patient)
print(f"Predicted Systolic BP: {predicted_bp[0]:.2f} mmHg")
