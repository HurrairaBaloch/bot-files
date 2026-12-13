import requests
url = "https://api.example.com/orders"
r = requests.get(url, retries=3)
