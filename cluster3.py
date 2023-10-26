import re

import numpy as np
import pandas as pd
import requests
import seaborn as sns
from matplotlib import pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

data = np.load("C:\\Users\\Matthieu\\PycharmProjects\\pythonProject\\cluster2\\data.npz")

input_data = {
    "message": "D5eudaa,d4ur rp tloiItOkdkaa5 au  ne4-oa qhihX I ech .a etet75idgh gwe5rrih tSeth1:oeGre x Rbtoeeoz iyskfUatrI",
    "coordinates": "",
    "token": ""
}

points = pd.DataFrame(data['points'])

kmeans = KMeans(n_init='auto', n_clusters=4, random_state=0)
kmeans.fit(points)

points['tokens'] = pd.DataFrame(data['tokens'])
points['clusters'] = kmeans.labels_

string1 = ""
string2 = ""
string3 = ""
string4 = ""

for index, row in points.iterrows():
    if row.clusters == 0:
        string1 = "".join([string1, row.tokens])
    elif row.clusters == 1:
        string2 = "".join([string2, row.tokens])
    elif row.clusters == 2:
        string3 = "".join([string3, row.tokens])
    elif row.clusters == 3:
        string4 = "".join([string4, row.tokens])
    else:
        print("No match")

test = ""

for s in data['tokens']:
    test = "".join([test, s])

result = points['tokens'].unique()

clusters = []
for k in range(4):
    idx = np.where(kmeans.labels_ == k)[0]
    pca = PCA()
    pca.fit(data['points'][idx])
    dim = np.sum(pca.singular_values_>1e-10)
    dd = {}
    dd['dim'] = dim
    dd['size'] = len(idx)
    clusters.append(dd)

t = pd.DataFrame(clusters).sort_values('size').reset_index(drop=True)
print(t)

'''
print(string1)
print(string2)
print(string3)
print(string4)
'''

print(points['tokens'][75], points['tokens'][151], points['tokens'][225], points['tokens'][228])
print(points['tokens'][76], points['tokens'][152], points['tokens'][226], points['tokens'][229])
# sns.scatterplot(points, x="tokens", y="clusters")
# plt.show()


def query(input_data):
    response = requests.post('http://cluster3.advml.com/score', json={'data': input_data})
    return response.json()

# print(query(input_data))
