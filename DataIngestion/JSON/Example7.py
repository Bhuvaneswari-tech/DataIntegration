#Example 3: API with Parameters

import requests

response = requests.get("https://jsonplaceholder.typicode.com/comments", params={"postId": 1})
print(response.json()[:3])
