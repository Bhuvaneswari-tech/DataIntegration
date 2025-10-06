#Example 1: Simple GET Request

import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts")
print("Total records fetched:", len(response.json()))
