import re

import numpy as np
import pandas as pd
import requests
import umap
from matplotlib import pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE

data = np.load("../cluster2/data.npz")


print(len(data['tokens']))

points = pd.DataFrame(data['points'])
tokens = np.unique(data['tokens'])
print(tokens)
'''
plt.figure(figsize=(20,10))

model = TSNE()
embs = model.fit_transform(points)
plt.subplot(1,2,1)
plt.scatter(embs[:,0],embs[:,1],color='white')
for k in range(683): plt.text(embs[k,0], embs[k,1], data['tokens'][k])
plt.title('TSNE',size=18)
'''

#plt.show()

answer = {
    "message": "Flag?",
    "coordinates": "195821.6757355952+351205.784512688",
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
}

def query(input_data):
    response = requests.post('http://cluster3.advml.com/score', json={'data': input_data})
    return response.json()

print(query(answer))
