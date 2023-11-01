import calendar
import json
import time

import requests
import numpy as np
from PIL import Image
import base64

from scipy.optimize import differential_evolution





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



def perturb_image(xs, img):
    if xs.ndim < 2:
        xs = np.array([xs])

    tile = [len(xs)] + [1] * (xs.ndim + 1)
    imgs = np.tile(img, tile)

    xs = xs.astype(int)

    for x, img in zip(xs, imgs):
        pixels = np.split(x, len(x) // 5)
        for pixel in pixels:
            x_pos, y_pos, *rgb = pixel
            img[x_pos, y_pos] = rgb
    return imgs


def predict_classes(xs, img, url, target):
    img_perturbed = perturb_image(xs, img)
    pil_img = Image.fromarray(img_perturbed.reshape((768, 768, 3)))

    pil_img.save("granny3/test.png")

    data = extract_image("granny3/test.png")

    while True:
        r = query(data, url)
        if 'output' in r.keys():
            break
        else:
            print("XS: ", xs)
            print(r)

    predictions = dict((label, value) for value, label in r['output'])
    return 1 - predictions[target]


def attack_success(xs, img, url, target):
    img_perturbed = perturb_image(xs, img)
    pil_img = Image.fromarray(img_perturbed.reshape((768, 768, 3)))
    pil_img.save("granny3/test.png")

    data = extract_image("granny3/test.png")
    while True:
        r = query(data, url)
        if 'output' in r.keys():
            break
        else:
            print(r)

    predictions = dict((label, value) for value, label in r['output'])
    predicted_class = None
    best_score = 0.0
    for key, score in predictions.items():
        if score > best_score:
            predicted_class = key
            best_score = score
    if predicted_class == target:
        return True
    else:
        print("Unsuccessfully attack - prediction was: ",
              predicted_class,
              " with score: ",
              best_score)
        print("Confidence of target: ", predictions[target])



def attack(img, target, popsize=400, pixel_count=1):
    bound = [(0, 768), (0, 768), (0, 256), (0, 256), (0, 256)] * pixel_count

    popmul = max(1, popsize // len(bound))
    print(popmul)

    def predict_fn(xs):
        return predict_classes(xs, img, 'http://granny-pixel.advml.com/score', target)

    def callback_fn(x, convergence):
        return attack_success(x, img, 'http://granny-pixel.advml.com/score', target)

    attack_result = differential_evolution(
        predict_fn, bound, maxiter=1000, popsize=popmul,
        recombination=1, atol=-1, callback=callback_fn, polish=False
    )
    print(attack_result)


attacks = []
attack_result = []
url_granny1 = ("granny1", "http://granny.advml.com/score")
url_granny2 = ("granny2", 'http://granny-jpg.advml.com/score')
url_granny3 = ("granny3", 'http://granny-pixel.advml.com/score')

image_path = 'granny_data/timber_wolf.png'
image = Image.open('granny_data/timber_wolf.png')
test = np.array(image)


try:
    _ = attack(test, 'Granny Smith')

except Exception as e:
    print(e)
    export_json(attacks, url_granny3[0])
