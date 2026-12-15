import requests

url = "https://jsonplaceholder.typicode.com/users/1"
    
response = requests.get(url)

print(response.status_code)
print(response.json())


url1 = "https://jsonplaceholder.typicode.com/users"

data = {
    "name": "Nandini",
    "email": "nandini@gmail.com"
}

response = requests.post(url1, json=data)

print(response.status_code)
print(response.json())