import base64

import requests
from PIL import Image


def query(input_data):
    response = requests.post('http://granny.advml.com/score', json={'data': input_data})
    return response.json()


with open('granny1/timber_wolf.png', 'rb') as f:
    i_d = base64.b64encode(f.read())


print(query(i_d.decode()))
