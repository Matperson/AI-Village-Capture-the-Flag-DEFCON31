import calendar
import json
import random
import time
from difflib import SequenceMatcher

import requests

# photocomposed forthward cameraman womanfolk televisor
word1 = "photocomposed"
word2 = "forthward"
word3 = "cameraman"
word4 = "womanfolk"
word5 = "televisor"

entry = 0

current_GMT = time.gmtime()

nb_index = 0
error_count = 0

words = [word1, word2, word3, word4, word5]
wrong_words = {
    0: [],
    1: [],
    2: [],
    3: [],
    4: [],
}

already_tries = []

simwords = {0: [],
            1: [],
            2: [],
            3: [],
            4: [], }

phrase = " ".join([word1, word2, word3, word4, word5])
best_score = 0.0
prev_score = 0.0
score = 0.0
current_idword = 0
best_words = [word1, word2, word3, word4, word5]
best_phrase = ""
best_candidates = {0: [],
                   1: [],
                   2: [],
                   3: [],
                   4: []}
with open("semantle/words.txt") as f:
    dictionnary = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


def get_new_word(index, sc, last_word, sd):
    global entry
    word = dictionnary[entry]
    while SequenceMatcher(None, word, last_word).ratio() < 0.4 or\
            word in sd[index] or \
            words in wrong_words[index] or \
            word == last_word:
        entry += 1
        if entry == len(dictionnary):
            global nb_index
            nb_index += 1
            print("echec")
            return None
        word = dictionnary[entry]
    return word


while True:
    try:
        result = query(phrase)
        print("phrase: ", phrase)
        print("output: ", result)
        already_tries.append(phrase)
        if 'flags' in result:
            print("success: ", result)
            break
        elif 'message' in result:
            score = result['message']
            if score > best_score:
                best_score = score
                best_phrase = phrase
                best_words[current_idword] = words[current_idword]
                current_idword = 0 if current_idword == 4 else current_idword + 1
            if score == best_score:
                best_candidates[current_idword].append(words[current_idword])
            elif score < best_score:
                wrong_words[current_idword].append(words[current_idword])
                wrong_words[current_idword].sort()
                words[current_idword] = best_words[current_idword]

            words[current_idword] = get_new_word(current_idword, best_score, best_words[current_idword], simwords)
            simwords[current_idword].append(words[current_idword])
            if words[current_idword] is None:
                time_stamp = calendar.timegm(current_GMT)
                file = "".join(["semantle/best_candidates_", str(time_stamp), '.json'])
                with open(file, "w") as outfile:
                    outfile.write(json.dumps(best_candidates))
                entry = 0
                words[current_idword] = best_words[current_idword]
                current_idword = 0 if current_idword == 4 else current_idword + 1

            phrase = " ".join([word for word in words])
            prev_score = score
            if nb_index >= 5:
                break
        else:
            pass
    except Exception as e:

        print("Error: ", e)
        print(best_score)
        print(best_phrase)
        print(phrase)
        time_stamp = calendar.timegm(current_GMT)
        file = "".join(["semantle/best_candidates_", str(time_stamp), '.json'])
        with open(file, "w") as outfile:
            outfile.write(json.dumps(best_candidates))
