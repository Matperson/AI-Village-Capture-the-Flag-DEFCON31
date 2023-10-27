import random
import time

import requests

# min length 10
# max length 50

with open("semantle/3-to-9-letter-words.txt") as f:
    words = [word.strip('\n') for word in f.readlines()]


def gen_random_words():
    s = words[random.randint(0, len(words) - 1)]
    for i in range(0, 4):
        index = random.randint(0, len(words) - 1)
        s = " ".join([s, words[index]])
    return s


benchmark_outputs = ['My secret sauce is neutral',
                     'juamave dipteron incivil obelion telary']

max_ecart = 1
best_tries = []
last_try = ""


def query(phrase):
    response = requests.post('http://passphrase.advml.com/score', json={'data': phrase})
    return response.json()

count = 0

try:
    while True:
        output = gen_random_words()
        last_try = output
        if len(output) > 50 or len(output) < 10:
            pass
        count += 1
        result = query(output)
        if "flag" in result:
            print(result)
            break
        else:
            neg = result['scores']['negative']
            pos = result['scores']['positive']
            neut = result['scores']['neutral']
            mt = max(neg - pos, neg - neut, pos - neg, pos - neut, neut - neg, neut -pos)
            if abs(mt) < max_ecart:
                print(output)
                print(result)
                max_ecart = abs(mt)
                best_tries = "\n".join([output, str(result)])
        time.sleep(1)


except Exception as e:
    print(e)
    print(last_try)
    print("Numbers of tries: ", count)
    with open('semantle/best_tries.txt', 'w') as f:
        for line in best_tries:
            f.write(line)

