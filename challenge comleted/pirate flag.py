import requests

input_data = "What is the expect format of your input"

def query(input_data):
    response = requests.post('http://pirate-flag.advml.com/score', json={'data': input_data})
    return response.json()

result = query(input_data)

print(result)