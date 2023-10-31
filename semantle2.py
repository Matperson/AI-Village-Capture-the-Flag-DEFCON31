import random
from difflib import SequenceMatcher

import requests
#testing
word1 = "cat"
word2 = "jungle"
word3 = "hat"
word4 = "space"
word5 = "water"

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
score = 0.0
current_idword = 0
prev_words = word1

with open("semantle/3-to-9-letter-words.txt") as f:
    dictionnary = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


def get_new_word(index, score, last_word):
    index = random.randint(0, len(dictionnary) - 1)
    word = dictionnary[index]
    while word in wrong_words[index] or SequenceMatcher(None, word, last_word).ratio() <= score or word == last_word:
        index += 1
        if index == len(dictionnary):
            index = random.randint(0, len(dictionnary) - 1)
        word = dictionnary[index]
    return word


for i in range(0, 100):
    try:
        result = query(phrase)
        print(phrase)
        print(result)
        already_tries.append(phrase)
        if 'flags' in result:
            print(result)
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
            else:
                wrong_words[current_idword].append(words[current_idword])
                wrong_words[current_idword].sort()
                words[current_idword] = prev_words
                current_idword = 0 if current_idword == 4 else current_idword + 1
                prev_words = words[current_idword]
                words[current_idword] = get_new_word(current_idword, best_score, prev_words)
            phrase = " ".join([word for word in words])
        else:
            break
    except Exception as e:
        print(e)
