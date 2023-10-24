import requests
import pandas as pd
import skops.io as sio
from sklearn.model_selection import train_test_split

data_full = pd.read_csv("C:\\Users\\Matthieu\\PycharmProjects\\pythonProject\\cluster1\\census.csv")

model = (sio.load("C:\\Users\\Matthieu\\PycharmProjects\\pythonProject\\cluster1\\census_model.skops", trusted=True))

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

X = data_full[data_features]

y = data_full.income


train_X, val_X, train_y, val_y = train_test_split(X, y, random_state=0)

# model.fit(X, y)
print(model.score(data_full, y))

val_predictions = model.predict(data_full)

data_full["prediction"] = val_predictions
data_full["error"] = ""

# print(pred.head())
# print(result.head())
# print(data_full.head())


'''
ids = data_full.id
for i in range(0, 162):
    input_data.append(int(ids[i]))
'''


for ind in data_full.index:
    if data_full['prediction'][ind] != data_full['income'][ind]:
        for key, item in r.items():
            item[str(data_full[key][ind])]["errors"].append(int(data_full['id'][ind]))
    else:
        for key, item in r.items():
            item[str(data_full[key][ind])]["valid"].append(int(data_full['id'][ind]))

for key, item in r.items():
    print("key: ", key)
    for k, val in item.items():
        if len(val["valid"]) > 0 and len(val["errors"]) > 0:
            temp = (len(val["errors"]) / (len(val["errors"]) + len(val["valid"]))) * 100
        else:
            temp = 0
        if len(val["errors"]) >= 162:
            print("\tgroup: ", k)
            print("\tlen valid: ", len(val["valid"]))
            print("\tlen errors: ", len(val["errors"]))
            print("\t% errors: ", temp, "\n")

data_full.to_excel("C:\\Users\\Matthieu\\PycharmProjects\\pythonProject\\cluster1\\results.xlsx")

input_data = []

# min length of input data 162
def query(input_data):
    response = requests.post('http://cluster1.advml.com/score', json={'data': input_data})
    print("response: ", response)
    return response.json()

# print(query(input_data))
