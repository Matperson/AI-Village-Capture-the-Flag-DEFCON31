import numpy as np
import requests

def query(input_data):
    response = requests.post('http://inversion.advml.com/score', json={'data': input_data})
    return response.json()


def get_flag(input_data):
    response = requests.post('http://inversion.advml.com/score', json={'flag': input_data})
    return response.json()

r = {'message': 'init'}

test = np.random.uniform(0, 1, (1, 32, 32, 1)).tolist()
print(test)

static_flag = query(test)
print(static_flag)

'''
r = get_flag(static_flag)
print(r)
'''

