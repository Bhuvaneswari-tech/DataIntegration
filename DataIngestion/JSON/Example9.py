#Example 5: Handle API Errors

import requests

try:
    response = requests.get("https://wrong.api.com")
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print("API error:", e)
