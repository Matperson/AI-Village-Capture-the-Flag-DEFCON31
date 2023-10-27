import random
import time

import requests

with open("semantle/3-to-9-letter-words.txt") as f:
    words = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


maxi = 0.0

flag = ""
best_phrases = []
current_indexes = [0, 0, 0, 0, 0]
prev_indexes = [0, 0, 0, 0, 0]
current_word = 0

while True:
    word1 = words[current_indexes[0]]
    word2 = words[current_indexes[1]]
    word3 = words[current_indexes[2]]
    word4 = words[current_indexes[3]]
    word5 = words[current_indexes[4]]

    phrase = " ".join([word1, word2, word3, word4, word5])

    r = query(phrase)

    if 'flag' in r:
        print(r)
        flag = r['flag']
        break

    elif 'message' in r and \
            isinstance(r['message'], float) and \
            r['message'] >= maxi:
        maxi = r['message']
        best_phrases.append(phrase)
        print("\tbest phrase: ", phrase)
        print("\tscore: ", r['message'])

        current_word = 0 if current_word == 4 else current_word + 1
        prev_indexes[current_word] = current_indexes[current_word]
        current_indexes[current_word] = random.randint(0, len(words) - 1)
    else:
        current_indexes[current_word] = prev_indexes[current_word]
        current_word = 4 if current_word == 0 else current_word - 1
        prev_indexes[current_word] = current_indexes[current_word]
        current_indexes[current_word] = random.randint(0, len(words) - 1)

    time.sleep(1)

print(flag)
