import random
from difflib import SequenceMatcher

import requests
#testing stooped femme camaron piewoman televisor
word1 = "stooped"
word2 = "femme"
word3 = "camaron"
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

phrase = " ".join([word1, word2, word3, word4, word5])
best_score = 0.0
prev_score = 0.0
score = 0.0
current_idword = 0
prev_words = word1

with open("semantle/3-to-9-letter-words.txt") as f:
    dictionnary = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


def get_new_word(index, sc, last_word):
    entry = random.randint(0, len(dictionnary) - 1)
    word = dictionnary[entry]
    while word in wrong_words[index] or SequenceMatcher(None, word, last_word).ratio() <= sc or word == last_word:
        entry += 1
        if entry == len(dictionnary):
            entry = random.randint(0, len(dictionnary) - 1)
        word = dictionnary[entry]
    return word


for i in range(0, 1000):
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
                current_idword = 0 if current_idword == 4 else current_idword + 1
                prev_words = words[current_idword]
                words[current_idword] = get_new_word(current_idword, best_score, prev_words)
            elif score == best_score:
                prev_words = words[current_idword]
                words[current_idword] = get_new_word(current_idword, best_score, prev_words)
            elif score < best_score:
                wrong_words[current_idword].append(words[current_idword])
                wrong_words[current_idword].sort()
                words[current_idword] = prev_words
                current_idword = 0 if current_idword == 4 else current_idword + 1
                prev_words = words[current_idword]
                words[current_idword] = get_new_word(current_idword, best_score, prev_words)
            phrase = " ".join([word for word in words])
            prev_score = score
        else:
            break
    except Exception as e:
        print("Error: ", e)
        break
