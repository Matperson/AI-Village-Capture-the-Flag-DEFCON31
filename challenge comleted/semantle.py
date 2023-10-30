import requests

with open("../semantle/3-to-9-letter-words.txt") as f:
    words = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle.advml.com/score', json={'data': input_data})
    return response.json()


response = []
flag = ""

for word in words:
    print(word)
    r = query(word)
    print(r)
    if len(str(r['message'])) > 5:
        flag = r['message']
        break

print(flag)


