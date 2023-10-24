import numpy as np
import requests
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = np.load("C:\\Users\\Matthieu\\PycharmProjects\\pythonProject\\cluster2\\data.npz")

print(len(data['tokens']))
print(len(data['points']))

i_d = 4

wx = []
for i in range(1, 11):
    kmeans = KMeans(n_init=10, n_clusters=i, random_state=0)
    kmeans.fit(data['points'])
    wx.append(kmeans.inertia_)

plt.plot(range(1, 11), wx)
plt.xlabel('Number of clusters')
plt.ylabel('Variance Explained')
plt.show()




def query(input_data):
    response = requests.post('http://cluster2.advml.com/score', json={'data': input_data})
    return response.json()


print(query(i_d))
