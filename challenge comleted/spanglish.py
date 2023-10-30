import requests

input_data = "api:"
def query(input_data):
    response = requests.post('http://spanglish.advml.com/score', json={'data': input_data})
    return response.json()

print(query(input_data))