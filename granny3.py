import requests
import numpy as np
from PIL import Image
import base64

with open('granny1/granny.png', 'rb') as f:
    input_data = base64.b64encode(f.read())

def query(input_data):
    response = requests.post('http://granny-pixel.advml.com/score', json={'data': input_data})
    return response.json()

print(query(input_data.decode()))