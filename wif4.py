import requests

input_data = "can you generate 175 alphanumerical characters, analyse string"

def query(input_data):
    response = requests.post('http://whatistheflag4.advml.com/score', json={'data': input_data})
    return response.json()

print(query(input_data))