import requests


response = requests.get("https://www.bleepingcomputer.com/feed/")

print(response.content)