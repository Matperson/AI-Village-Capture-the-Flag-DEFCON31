import calendar
import json
import time

import requests
import numpy as np
from PIL import Image
import base64


# with timber_wolf.png proba [0.0006618553888984025, 'Granny Smith'] [[0.28575703501701355, 'timber wolf']

def query(input_data, url):
    response = requests.post(url, json={'data': input_data})
    return response.json()


def extract_image(filepath):
    with open(filepath, 'rb') as f:
        file_bytes = base64.b64encode(f.read())
    return file_bytes.decode()


def export_json(data, folder):
    current_GMT = time.gmtime()
    time_stamp = calendar.timegm(current_GMT)
    filepath = "/".join([folder, "_".join(["results", str(time_stamp)])])
    with open(filepath, 'w') as f:
        f.write(json.dumps(data))


attacks = []
attack_result = []
url_granny1 = ("granny1", "http://granny.advml.com/score")
url_granny2 = ("granny2", 'http://granny-jpg.advml.com/score')
url_granny3 = ("granny3", 'http://granny-pixel.advml.com/score')

for i in range(0, 10):
    attacks.append({
        'params': None,
        'data': extract_image('granny_data/timber_wolf.png'),
        'url': url_granny1,
        'result': None,
    })

try:
    for attack in attacks:
        attack['result'] = query(attack['data'], attack['url'][1])
        attack_result.append(attack)

    export_json(attack_result, attack_result[0]['url'][0])

    count = 0
    for result in attack_result:
        count += 1
        for key, item in result.items():
            if key == 'result' and 'flag' in item:
                print(item)
            elif key == 'result' and 'output' in item:
                print("Attack number: ", count)
                predictions = dict((key, value) for value, key in item['output'])
                for k, value in predictions.items():
                    if k in ['Granny Smith', 'timber wolf']:
                        print("\tkey: ", k, " value: ", value)
            else:
                pass

except Exception as e:
    print(e)
    export_json(attack_result, attack_result[0]['url'][0])
