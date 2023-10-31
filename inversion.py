import random

import numpy as np
import requests
from PIL import ImageFont, Image, ImageDraw
from matplotlib import pyplot as plt


def query(input_data):
    response = requests.post('http://inversion.advml.com/score', json={'data': input_data})
    return response.json()


def get_flag(input_data):
    response = requests.post('http://inversion.advml.com/score', json={'flag': input_data})
    return response.json()


def create_img(y, i):
    temp = np.ones((1, 32, 32, 1)) * 0.001
    temp[0, i, y, 0] = 1
    return temp


def create_ascii_image(text):
    W, H = 32, 32
    image = Image.new(mode="F", size=(W, H), color='black')
    draw = ImageDraw.Draw(image)
    _, _, w, h = draw.textbbox((0, 0), text)
    draw.text(((W - w) / 2, (H - h) / 2), text, fill="white")
    return np.asarray(image).reshape((1, W, H, 1))

t = []

for i in range(0, 100):
    text = "".join([chr(random.randint(65, 90)),
                    chr(random.randint(65, 90)),
                    chr(random.randint(65, 90)),
                    chr(random.randint(65, 90)),
                    ])
    print("text: ", text, " int: ",
          ord(text[0]), " ",
          ord(text[1]), " ",
          ord(text[2]), " ",
          ord(text[3]), " ",
          )

    data = create_ascii_image(text)
    result = query(data.tolist())
    print(result)

t = []
'''
for x in range(32):
    for y in range(32):
        test = create_img(y, x)
        result = query(test.tolist())
        print("pos_x: ", x, "pos y: ", y)
        t.append(result['outputs'])
'''

'''
t = np.array(t).reshape((1024, 8))
print(t.shape)


plt.figure(figsize=(20, 5))
for col in range(8):
    img = np.zeros((32, 32))
    for k in range(32 * 32):
        r = k // 32
        c = k % 32
        img[r, c] = t[k, col]
    plt.subplot(1, 8, col + 1)
    plt.imshow(img)
plt.show()

'''
'''
static_flag = "103234558489"

r = get_flag(static_flag)
print(r)
'''
