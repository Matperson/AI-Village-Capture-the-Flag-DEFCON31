import json
import random
import time

import requests

# min length 10
# max length 50

with open("semantle/3-to-9-letter-words.txt") as f:
    words = [word.strip('\n') for word in f.readlines()]


def get_index(w_words):
    while True:
        index = random.randint(0, len(words) - 1)
        if words[index] not in w_words:
            return index


wrong_words = [[], [], [], [], []]

test = []
current_index = 0
prev_index = 1


def gen_random_words():
    global test
    while True:
        for i in range(0, 5):
            index = get_index(wrong_words[i])
            test.append(words[index])
        if 10 <= len(" ".join([word for word in test])) <= 50:
            return
        else:
            test = []


max_ecart = 1
best_tries = []

last_try = ""


def get_new_index(w_words):
    while True:
        index = random.randint(0, len(words) - 1)
        if words[index] not in w_words:
            return index


def query(phrase):
    response = requests.post('http://passphrase.advml.com/score', json={'data': phrase})
    return response.json()


count = 0
gen_random_words()
output = " ".join([t for t in test])

try:
    while True:

        last_try = output
        count += 1

        result = query(output)

        if "flag" in result:
            print(result)
            break

        else:
            neg = result['scores']['negative']
            pos = result['scores']['positive']
            neut = result['scores']['neutral']

            mt = max(neg - pos, neg - neut, pos - neg, pos - neut, neut - neg, neut - pos)

            if abs(mt) < max_ecart:
                print(output)
                print(result)
                max_ecart = abs(mt)
                best_tries.append("\n".join([output, str(result) + '\n']))
                prev_index = current_index
                current_index = 0 if current_index == 4 else current_index + 1
                test[current_index] = words[get_new_index(wrong_words[current_index])]
            elif abs(mt) >= max_ecart:
                test[current_index] = words[get_new_index(wrong_words[current_index])]

        output = " ".join([t for t in test])
        time.sleep(1)


except Exception as e:
    print(e)
    print(last_try)
    print("Numbers of tries: ", count)
    with open('passphrase/best_tries.txt', 'a') as f:
        for line in best_tries:
            f.write(line)
    wt = {
        "one": wrong_words[0],
        "two": wrong_words[1],
        "three": wrong_words[2],
        "four": wrong_words[3],
        "five": wrong_words[4]
    }
    with open('passphrase/wrong_words.json', 'w') as f:
        f.write(json.dumps(wt))
