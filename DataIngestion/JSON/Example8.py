#Example 4: POST Data

import requests

response = requests.post("https://jsonplaceholder.typicode.com/posts",
                         json={"title": "New Post", "body": "Hello World", "userId": 1})
print(response.json())
