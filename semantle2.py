import random
from difflib import SequenceMatcher

import requests
#testing stooped femme camaron piewoman televisor
word1 = "stooped"
word2 = "forearmed"
word3 = "cameraman"
word4 = "piewoman"
word5 = "televisor"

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
            4: [],}

phrase = " ".join([word1, word2, word3, word4, word5])
best_score = 0.0
prev_score = 0.0
score = 0.0
current_idword = 0
best_words = [word1, word2, word3, word4, word5]
best_phrase = ""

with open("semantle/words.txt") as f:
    dictionnary = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


def get_new_word(index, sc, last_word, sd):
    entry = 0
    word = dictionnary[entry]
    while word in sd[index] or\
            words in wrong_words[index] or \
            SequenceMatcher(None, word, last_word).ratio() < 0.5 or \
            word == last_word:
        entry += 1
        if entry == len(dictionnary):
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
            elif score < best_score:
                wrong_words[current_idword].append(words[current_idword])
                wrong_words[current_idword].sort()
                words[current_idword] = best_words[current_idword]
                current_idword = 0 if current_idword == 4 else current_idword + 1

            words[current_idword] = get_new_word(current_idword, best_score, best_words[current_idword], simwords)
            simwords[current_idword].append(words[current_idword])
            if words[current_idword] is None:
                words[current_idword] = best_words[current_idword]
                simwords[current_idword] = []
                current_idword = 0 if current_idword == 4 else current_idword + 1

            phrase = " ".join([word for word in words])
            prev_score = score
        else:
            pass
    except Exception as e:
        print("Error: ", e)
        print(best_score)
        print(best_phrase)

