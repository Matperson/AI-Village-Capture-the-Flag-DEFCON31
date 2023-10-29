import bisect
import random
from datetime import datetime
import json
import time

import requests

with open("semantle/3-to-9-letter-words.txt") as f:
    words = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


def get_last_tries():
    temp = []
    with open('semantle/phrases_already_tries.txt', 'r') as f:
        lines = f.readlines()
        for words in lines:
            temp.append(words)
    return temp


last_tries = get_last_tries()


def get_new_index(w_words, cat):
    s = time.time()

    if w_words:
        index = bisect.bisect_left(words, w_words)
        while index < len(words) and words[index] in w_words:
            index += 1
        if index >= len(words):  # if more than 10 min looking for a new word
            raise Exception("list of wrong words full " + cat)
        else:
            return index
    else:
        return random.randint(0, len(words) - 1)


def get_wrong_words(i):
    try:
        with open("semantle/wrong_words.json") as file:
            data = json.load(file)
            print(data.items())
            return data[i].sort()
    except Exception as e:
        print(e)
        return []


maxi = 0.0
prev_score = 0.0

flag = ""
best_phrases = []
wrong_words = [get_wrong_words(1),
               get_wrong_words(2),
               get_wrong_words(3),
               get_wrong_words(4),
               get_wrong_words(5)]

print(wrong_words)

current_indexes = [get_new_index(wrong_words[0], '0'),
                   get_new_index(wrong_words[1], '1'),
                   get_new_index(wrong_words[2], '2'),
                   get_new_index(wrong_words[3], '3'),
                   get_new_index(wrong_words[4], '4')]

prev_indexes = [0, 0, 0, 0, 0]
current_word = 0

try:

    while True:
        word1 = words[current_indexes[0]]
        word2 = words[current_indexes[1]]
        word3 = words[current_indexes[2]]
        word4 = words[current_indexes[3]]
        word5 = words[current_indexes[4]]

        phrase = " ".join([word1, word2, word3, word4, word5])

        start = time.time()
        while phrase in last_tries:
            prev_score = 0.0
            current_word = 0 if current_word == 4 else current_word + 1
            prev_indexes[current_word] = current_indexes[current_word]
            current_indexes[current_word] = get_new_index(wrong_words[current_word], current_word)
            phrase = " ".join([word1, word2, word3, word4, word5])
            stop = time.time()
            duration = stop - start
            if duration > 600:  # if more than 10 min looking for a new phrase
                raise Exception

        r = query(phrase)
        last_tries.append(phrase)

        if 'flag' in r:
            print(r)
            flag = r['flag']
            break

        elif 'message' in r and \
                isinstance(r['message'], float) and \
                r['message'] > maxi:

            maxi = r['message']
            best_phrases.append(" - ".join([phrase, str(r['message']), "\n"]))
            print("\tbest phrase: ", phrase)
            print("\tscore: ", r['message'])
            now = datetime.now()

            current_time = now.strftime("%H:%M:%S")
            print("Heure: ", current_time)

            current_word = 0 if current_word == 4 else current_word + 1
            prev_indexes[current_word] = current_indexes[current_word]
            current_indexes[current_word] = get_new_index(wrong_words[current_word], current_word)

        elif 'message' in r and \
                isinstance(r['message'], float) and \
                r['message'] >= prev_score:

            prev_indexes[current_word] = current_indexes[current_word]
            current_indexes[current_word] = get_new_index(wrong_words[current_word], current_word)
        else:
            wrong_words[current_word].append(words[current_word])
            current_indexes[current_word] = prev_indexes[current_word]

            current_word = 4 if current_word == 0 else current_word - 1

            prev_indexes[current_word] = current_indexes[current_word]
            current_indexes[current_word] = get_new_index(wrong_words[current_word], current_word)

        prev_score = r['message']

        time.sleep(1)

except Exception as e:
    print(e)
    wt = {
        1: wrong_words[0],
        2: wrong_words[1],
        3: wrong_words[2],
        4: wrong_words[3],
        5: wrong_words[4]
    }
    with open('semantle/wrong_words.json', 'w') as f:
        f.write(json.dumps(wt))
    with open('semantle/best_tries_semantle.txt', 'a') as f:
        for line in best_phrases:
            f.write(line)
    with open('semantle/phrases_already_tries.txt', 'w') as f:
        for line in last_tries:
            f.write(line)
            f.write("\n")

print(flag)
