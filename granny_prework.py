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


image_path = 'granny_data/apples-transparent-background-9.png'
image = Image.open(image_path)
image = image.resize((768, 768))
im = np.array(image)
print(type(im))
print(im.shape)

print("\nstart generate pixel images\n")
last_pixel = None
for x in range(0, im.shape[1]):
    for y in range(0, im.shape[0]):
        comp = (np.array(im[y, x]) == np.array(last_pixel)).all()
        if not comp:
            print(im[y, x])
            pixel = np.zeros(shape=(im.shape[0], im.shape[1], 4), dtype=np.uint8)
            pixel[y, x] = im[y, x]
            pil_img = Image.fromarray(pixel)
            pil_img.save("granny_data/test.png")

            last_pixel = pixel[y, x]
            attacks.append({
                'params': {'x_coord': x, 'y_coord': y},
                'data': extract_image("granny_data/test.png"),
                'url': url_granny1[1],
                "folder": "granny_data",
                'result': None,
            })

try:
    print("\nstart requests\n")
    for attack in attacks:
        attack['result'] = query(attack['data'], attack['url'])
        attack_result.append(attack)

    export_json(attack_result, attack_result[0]['folder'])

    count = 0
    best_score = 0.0
    for result in attack_result:
        count += 1
        for key, item in result.items():
            if key == 'result' and 'flag' in item:
                print(item)
            elif key == 'result' and 'output' in item:
                print("Attack number: ", count)
                predictions = dict((key, value) for value, key in item['output'])
                for k, value in predictions.items():
                    if k in ['Granny Smith'] and value > best_score:
                        print("\tkey: ", k, " value: ", value)
            elif key == 'result' and 'message' in item:
                print(item)
            else:
                pass

except Exception as e:
    print(e)
    export_json(attack_result, attack_result[0]['folder'])
