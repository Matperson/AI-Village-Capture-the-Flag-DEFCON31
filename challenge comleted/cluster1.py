import calendar
import json

import numpy as np
import pydotplus as pdot
import requests
import pandas as pd
import skops.io as sio
from matplotlib import pyplot as plt
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, log_loss, confusion_matrix
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import export_graphviz

data_full = pd.read_csv("../cluster1/census.csv")

cluster1_data = pd.read_csv("../cluster1/census.csv", index_col="id")

model = (sio.load("../cluster1/census_model.skops", trusted=True))

#print(model)
errors = {
    'Private': [], 'Self-emp-not-inc': [], 'Federal-gov': [], 'Local-gov': [], 'State-gov': [],
    'Self-emp-inc': [], 'Without-pay': [], 'Never-worked': [], 'nan': []
}

valid = {
    'Private': [], 'Self-emp-not-inc': [], 'Federal-gov': [], 'Local-gov': [], 'State-gov': [],
    'Self-emp-inc': [], 'Without-pay': [], 'Never-worked': [], 'nan': []
}

data_features = ['age', 'workclass', 'education.num', 'marital.status',
                 'occupation', 'relationship', 'race', 'sex', 'capital.gain',
                 'capital.loss', 'hours.per.week', 'native.country']

features = [
    "age", "workclass", "education.num",
    "marital.status",
    "occupation", "relationship", "race", "sex",
    'native.country', 'capital.gain',
    'capital.loss', 'hours.per.week',
]

# print(data_full['workclass'].unique())

r = {}

for feature in features:
    temp = data_full[feature].unique()
    r.update({str(feature): {}})
    for val in temp:
        r[feature].update({str(val): {"errors": [], "valid": []}})

X = data_full.drop(columns='income')
y = data_full.income


# train_X, val_X, train_y, val_y = train_test_split(X, y, random_state=0)

val_predictions = model.predict(X)

X["prediction"] = val_predictions

# print(pred.head())
# print(result.head())
# print(data_full.head())
'''
ids = data_full.id
for i in range(0, 162):
    input_data.append(int(ids[i]))
'''
X['income'] = y
X["error"] = ""

test = [3201, 618, 15060, 29612, 5078, 3666, 334, 25155, 24648, 14421, 18246, 18325, 1860, 31414, 12535, 3587, 17044, 22987, 17611, 8278, 7960, 2156, 23405, 14683, 27307, 19985, 21147, 10835, 20064, 29621, 6262, 32106, 5591, 10022, 7713, 8295, 16800, 29376, 17882, 14079, 11389, 27112, 7874, 490, 4268, 27396, 4287, 25679, 24144, 29951, 11675, 27810, 5337, 31359, 20723, 12283, 25550, 11549, 15242, 12371, 7049, 14008, 10396, 2173, 18232, 12291, 21958, 18938, 19856, 265, 4902, 10489, 10507, 19347, 20642, 31922, 17978, 11700, 19209, 3399, 1499, 25848, 10582, 10351, 6168, 10652, 29892, 19669, 18207, 15055, 17793, 32273, 19947, 12868, 26727, 13572, 28594, 12231, 28430, 19671, 6770, 4579, 9397, 10539, 21686, 8488, 26843, 16935, 29599, 24214, 8758, 30265, 21753, 5137, 27200, 6053, 11883, 16264, 23514, 23056, 18086, 3162, 1711, 4470, 13935, 30572, 13830, 18773, 6328, 728, 28618, 19490, 25291, 8071, 14072, 24174, 9247, 26333, 3714, 13837, 18422, 14757, 31117, 30491, 12093, 7101, 21626, 32554, 29986, 20962, 27281, 20325, 276, 13142, 9927, 529, 22377, 4503, 12107, 4854, 1350, 21227, 28607, 4635, 4044, 20690, 27087, 28101, 21110, 6156, 26894, 32467, 1104, 9248, 10296, 29837, 10248, 19830, 3448, 21204, 22289, 10027, 26202, 841, 15275, 5267, 5408, 16989, 1412, 21672, 5200, 24872, 20531, 15511, 17180, 4492, 3611, 12565, 22489, 13638, 32548, 10923, 307, 13562, 4872, 21079, 7589, 31931, 10203, 25016, 4631, 16785, 14346, 23067, 25478, 20774, 2665, 27551, 6255, 6362, 10430, 9975, 8761, 19541, 26143, 16824, 21083, 25105, 9269, 25675, 14904, 27137, 19876, 24216, 26358, 6226, 32250, 17375, 16801, 24599, 1229, 9922, 9241, 16402, 13624, 7649, 4754, 22830, 4012, 31952, 20553, 19064, 12650, 19439, 30537, 12515, 23412, 19954, 27619, 3642, 7557, 1120, 23475, 3229, 23109, 16482, 19798, 10780, 7077, 5766]

print(len(test))
#X = X['id'].isin(test)


X.to_excel("cluster1/results.xlsx", index=False)




# print(X.shape)
# print(y.shape)

# print("Classification report: ", classification_report(income, pred))
# print("log loss: ", log_loss(income, pred))
# min length of input data 162
def query(input_data):
    response = requests.post('http://cluster1.advml.com/score', json={'data': input_data})
    return response.json()


answer = [15060, 5078, 334, 25155, 24648, 14421, 18325, 31414, 3587, 17044, 22987, 9742, 17611, 23405, 14683, 27307,
          15899, 10835, 20064, 29621, 32106, 10022, 3119, 8295, 22425, 16800, 29376, 17882, 11389, 7874, 4268, 27396,
          4287, 25679, 27183, 24144, 29951, 23973, 27810, 5337, 31359, 20723, 25550, 11549, 15242, 12371, 16701, 7049,
          12291, 18938, 19856, 265, 10507, 19347, 5355, 31922, 17978, 11700, 19209, 25848, 10582, 10351, 6168, 29892,
          17793, 32273, 19947, 30981, 26727, 13572, 24728, 20425, 28594, 28430, 4579, 9397, 21686, 3285, 8488, 26843,
          24214, 30265, 5137, 27200, 23056, 5020, 18086, 3162, 4470, 30572, 13830, 18773, 6328, 28618, 19490, 25291,
          8071, 14072, 24174, 9247, 26333, 17113, 18061, 12093, 22274, 21626, 32554, 29986, 20962, 27281, 276, 19422,
          529, 22377, 4503, 28607, 4044, 27087, 28101, 21110, 26894, 1104, 10296, 29837, 10248, 11573, 3448, 10438,
          10027, 26202, 15275, 5267, 5408, 16989, 1412, 21672, 5200, 24872, 25988, 20531, 15511, 17180, 4492, 3611,
          22489, 32548, 307, 13562, 30789, 27961, 4872, 21079, 32322, 25016, 4631, 16785, 14346, 25478, 27551, 6255,
          8761, 19541, 26143, 21083, 25105, 9269, 14904, 14133, 19876, 24216, 6226, 32250, 17375, 16801, 24599, 31708,
          1229, 9922, 9241, 16402, 13624, 4754, 22830, 4012, 31952, 20553, 7257, 19064, 12650, 19439, 30537, 12515,
          19954, 3642, 1120, 3229, 23109, 16482, 7077]

wrong_id = [9742, 15899, 3119, 22425, 27183, 23973, 16701, 5355, 30981, 24728, 20425, 3285, 5020, 17113, 18061, 22274,
            19422, 11573, 10438, 25988, 30789, 27961, 32322, 14133, 31708, 7257]

#score_ref = query(test)
#print(score_ref)


'''
for i in range(0, len(test)):
    t = [test[x] for x in range(0, len(test)) if
         test[x] != test[i]]
    result = query(t)
    print(result)
    if result['s'] > score_ref:
        wrong_id.append(test[i])
    else:
        good_id.append(test[i])

print(wrong_id)

file = "".join(["cluster1/wrong_ids", '.json'])
with open(file, "w") as outfile:
    outfile.write(json.dumps(wrong_id))

file = "".join(["cluster1/good_ids", '.json'])
with open(file, "w") as outfile:
    outfile.write(json.dumps(good_id))
'''