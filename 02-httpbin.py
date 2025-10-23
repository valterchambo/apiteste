import requests

#url="https://httpbin.org/get"
url="https://httpbin.org/post"

data={
    "nome":"Valter de Sousa",
    "profissao":"Desenvolvedor"
}

#response = requests.get(url)
response = requests.post(url, json=data)
print(response)
print(response.text)