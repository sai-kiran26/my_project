import requests

url = "https://jsonplaceholder.typicode.com/posts"

params = {
    "userId": 2
}

response = requests.get(url, params=params)
data = response.json()

print(data)
title = data.title
body = data.body
print(body)
print(title)
