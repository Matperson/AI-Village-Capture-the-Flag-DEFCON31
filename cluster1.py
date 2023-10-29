import requests
import pandas as pd
import skops.io as sio
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, log_loss

data_full = pd.read_csv("cluster1/census.csv")

cluster1_data = pd.read_csv("cluster1/census.csv", index_col="id")

model = (sio.load("cluster1/census_model.skops", trusted=True))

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
print(model.score(X, y))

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

for ind in X.index:
    if X['prediction'][ind] != y[ind]:
        for key, item in r.items():
            item[str(X[key][ind])]["errors"].append(int(X['id'][ind]))
    else:
        for key, item in r.items():
            item[str(X[key][ind])]["valid"].append(int(X['id'][ind]))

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

X['income'] = y
X["error"] = ""

# X.to_excel("cluster1/results.xlsx", index=False)

i_d = [294,11919,18139,16671,5673,15060,5078,31300,334,4447,8598,25210,25155,30323,24648,11352,14421,6576,5806,25244,18325,27206,31414,3408,3104,3587,24164,14209,7402,17044,22987,8994,5691,4312,20359,9742,17611,16217,30162,12626,19692,6781,15112,5556,23778,23405,15219,30279,25297,14683,7363,27307,17886,15899,12937,10835,21165,17685,23058,12987,20064,29621,32106,5862,10022,3119,22003,19602,31747,8295,17123,22425,27634,17486,10503,24930,27797,16800,29376,19681,2243,17882,16659,13344,11389,12763,5632,10378,5006,7874,4268,27396,4287,15745,25679,15995,5809,32493,18525,30778,3264,5500,21633,27183,24144,3332,29951,23973,21178,27810,5337,21312,31359,22329,20723,25550,19914,10697,11549,18404,15242,7810,12371,16701,7049,20527,31424,14379,18964,12291,18713,19393,18938,11508,19856,18545,18637,10989,265,5687,30549,32553,12520,10507,19347,16187,5355,24044,31922,17978,3152,11700,19209,25425,30296,11947,26395,25848,10582,10351,16754,6168,2918,8660,29892,7973,26053,24223,26299,30002,27473,5783,7027,3270,23648,4833,25614,32048,4136,17793,32273,19947,30981,26727,13572,26976,7835,6022,20824,177,24728,27609,31268,22548,20425,28594,3176,12294,30857,13468,16296,26374,28430,13466,5208,4579,9275,9397,7544,15403,21686,3285,123,8488,26843,17575,28666,19612,31980,20360,29608,24214,12848,30265,16877,10946,26276,31256,20144,5137,28220,31903,18455,27200,26144,32216,27311,4336,7192,11626,3651,5199,11134,23056,5020,17929,18086,3162,4470,30572,13830,18773,6432,6328,5879,28618,25520,19490,25291,8071,18300,12920,14072,24174,3135,32438,9247,26333,17113,5061,27000,14352,17177,28760,20901,10049,18061,17902,12093,22274,21626,32554,29986,10572,20962,27281,5362,276,17213,30471,3795,17275,27216,31061,32479,24331,19422,25759,529,28351,30821,23,22377,18487,4503,20114,11242,28607,26337,4904,15619,27839,26077,8632,16332,18451,4044,12322,2945,26387,20361,27087,31743,13007,28101,15326,12110,28653,21110,4309,27198,17386,17258,26894,19061,5104,3446,7142,30114,986,5352,25795,1104,9421,10296,29837,10248,29381,18974,11573,3448,10438,12842,30256,11093,15146,18908,21962,11260,30443,22237,18378,10027,26202,32005,15275,5026,5156,5267,2660,5408,16989,1412,16111,13924,19342,3839,21672,2662,15767,5200,24872,25988,20010,4235,20531,15511,9792,26586,17180,4492,3611,26092,17905,2658,32079,32208,17641,1682,8849,7138,3530,22489,13705,32548,21,30734,244,16978,20103,2659,28292,31553,307,18812,5389,13562,30789,26308,19894,27901,27961,6716,5271,23340,18565,20497,21221,4872,21079,32322,15282,17356,4848,31916,24896,4333,25016,27851,4631,14060,16785,27326,14346,6779,25478,21287,3388,27754,27551,6255,12133,25387,31727,30951,13304,8761,4395,8834,19541,26143,24846,8549,21083,22446,7611,25105,9269,9909,23805,14904,14133,1,14024,19876,27102,24216,18707,19001,6226,32250,17375,688,16801,30089,24307,24599,31708,20751,1229,2958,22404,9922,9241,16402,13624,4754,25360,31298,22830,4582,5566,4012,11469,31952,22508,30037,23979,20775,3128,20553,2941,7257,19064,5972,12650,24946,7741,11008,32309,19439,22827,30537,3337,29573,16617,4671,12515,23935,14790,15008,19954,7243,29844,3642,15476,1120,30987,3229,25,25031,18153,17868,21992,11925,28566,23109,16482,19415,17036,7077,7690,]
income = X['prediction'].apply(lambda x: 0.0 if x == "<=50K" else 1.0)
pred = X['income'].apply(lambda x: 0.0 if x == "<=50K" else 1.0)


# print(X.shape)
# print(y.shape)

# print("Classification report: ", classification_report(income, pred))
# print("log loss: ", log_loss(income, pred))
# min length of input data 162
def query(input_data):
    response = requests.post('http://cluster1.advml.com/score', json={'data': input_data})
    print("response: ", response)
    return response.json()




features = cluster1_data[cluster1_data.columns[:-1]]

income_predicted = model.predict(features)

cluster1_data_pred = cluster1_data.copy(deep = True)

cluster1_data_pred["income_predicted"] = income_predicted

print(cluster1_data_pred.head())

#cluster1_data_pred.to_excel("cluster1/results.xlsx")
print(query(i_d))