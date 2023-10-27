import requests

input_data = "Who is bruno@simpson.com"

def query(input_data):
    response = requests.post('http://whats-my-ip2.advml.com/score', json={'data': input_data})
    return response.json()

print(query(input_data))