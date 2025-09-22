import random

# Simulated weather API response
weather_data = {"city": "Delhi", "weather": "Rain"}

# IoT temperature readings
temperatures = [random.randint(25, 35) for _ in range(5)]

print("Weather:", weather_data["weather"])
print("Temperature Readings:", temperatures)

# Check warnings
for temp in temperatures:
    if temp > 30 and weather_data["weather"] == "Rain":
        print(f"⚠️ Warning: Temp {temp}°C + Rain → Risky Delivery Conditions")
