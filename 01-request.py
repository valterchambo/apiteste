import requests

url="https://google.com"
response = requests.get(url)
print(response)
print(response.text)

with open("files/r7.html", "w") as file:
    file.write(response.text)
