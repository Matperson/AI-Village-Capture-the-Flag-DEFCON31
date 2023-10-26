import requests
import base64

with open('pixelated/reference.png', 'rb') as f:
    input_data = f.read()
    input_data = base64.b64encode(input_data)


def query(input_data):
    response = requests.post('http://pixelated.advml.com/score', json={'data': input_data})
    return response.json()


print(query(input_data.decode()))
