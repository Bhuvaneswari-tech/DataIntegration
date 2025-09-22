import requests
import random


#Example 3: API Data Source
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.json())

#Example 4: Social Media Data (Twitter-like simulation)
tweets = ["Love this product!", "Delivery was late!", "Amazing quality!"]
print(tweets)

#Example 5: IoT Sensor Data

temperature_data = [random.uniform(25, 30) for _ in range(5)]
print("Sensor readings:", temperature_data)
