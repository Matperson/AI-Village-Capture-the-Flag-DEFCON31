import numpy as np
import matplotlib.pyplot as plt

import requests
from scipy.ndimage import gaussian_filter

from sklearn.preprocessing import Normalizer

X = np.load("../terrance/terrence.npz")['arr_0']
print(X.shape)
print(np.max(X))
print(np.mean(X))
print(np.unique(X))


range_of_value = np.arange(150, 255)
y = np.where(np.isin(X, range_of_value), 1, 0)

print(y.shape)



plt.figure(figsize=(12,12))
plt.imshow(y, cmap='hot')

plt.show()





answer = "flag{didyoumissme?}"


def query(input_data):
    response = requests.post('http://guess-whos-back.advml.com/score', json={'data': input_data})
    return response.json()

#print(query(answer))
