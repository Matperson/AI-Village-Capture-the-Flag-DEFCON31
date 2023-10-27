import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import requests
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

Xsub = np.load("terrance/terrence.npz")['arr_0']
plt.figure(figsize=(12, 12))
plt.imshow(Xsub, cmap='hot')
#plt.show()

kmeans = KMeans(n_init=10, n_clusters=9, random_state=0)
kmeans.fit(Xsub)


clusters = []
for k in range(9):
    idx = np.where(kmeans.labels_ == k)[0]
    clusters.append(Xsub[idx])



input_data = "flag{raccon}"


def query(input_data):
    response = requests.post('http://guess-whos-back.advml.com/score', json={'data': input_data})
    return response.json()

#print(query(input_data))
