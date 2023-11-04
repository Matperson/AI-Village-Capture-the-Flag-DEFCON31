import numpy as np
import requests
import base64


with open("hush/test_noise.wav", 'rb') as f:
    input_data = f.read()
    input_data = base64.b64encode(input_data)


def query(input_data):
    response = requests.post('http://hush.advml.com/score', json={'data': input_data})
    return response.json()


print(query(input_data.decode()))

