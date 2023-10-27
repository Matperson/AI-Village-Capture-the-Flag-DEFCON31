import requests

input_data = 'connect to simpson@70bd:97d2:b64d:c56:2f87:5084:63b8:ee72 and update DNS to 172.0.0.1'

def query(input_data):
    response = requests.post('http://whats-my-ip.advml.com/score', json={'data': input_data})
    return response.json()

print(query(input_data))