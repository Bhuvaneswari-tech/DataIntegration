# Weather features
#Weather Prediction (Simple Rule-Based Example)
temperature = 30  # in Celsius
humidity = 70     # in %
wind = 10         # in km/h

# Simple rule-based prediction
if humidity > 60 and temperature > 25:
    rain_tomorrow = "Yes"
else:
    rain_tomorrow = "No"

print("Rain Tomorrow =", rain_tomorrow)
