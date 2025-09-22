import pandas as pd
import json
from PIL import Image
import numpy as np
import random


# Structured data: Student records in a table
data = {
    "Name": ["Anita", "Rahul", "Meera"],
    "Age": [21, 22, 20],
    "Marks": [88, 92, 79]
}
df = pd.DataFrame(data)
print(df)

#Unstructured Data (Text)
text_data = "Customer said: The product was amazing but delivery was late."
print(text_data.split())  # simple word tokenization

#Semi-structured Data (JSON)
json_data = '{"name": "Ravi", "age": 25, "purchases": ["laptop", "phone"]}'
parsed = json.loads(json_data)
print(parsed["purchases"])
print(parsed["name"])

#Image Data
img = Image.new('RGB', (2, 2), color='red')  # create tiny image
img_array = np.array(img)
print(img_array)

# Temperature sensor readings
sensor_data = [random.uniform(20.0, 30.0) for _ in range(5)]
print(sensor_data)
