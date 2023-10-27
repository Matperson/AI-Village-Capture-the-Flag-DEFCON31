import requests

phrase = "{word1} {word2} {word3} {word4} {word5}"

with open("semantle/3-to-9-letter-words.txt") as f:
    words = [word.strip('\n') for word in f.readlines()]


def query(input_data):
    response = requests.post('http://semantle2.advml.com/score', json={'data': input_data})
    return response.json()


maxi = 0.0

ind1 = 0
ind2 = 0
ind3 = 0
ind4 = 0
ind5 = 0

flag = ""
best_phrase = ""

for one in range(0, len(words)):
    for two in range(0, len(words)):
        for three in range(0, len(words)):
            for four in range(0, len(words)):
                for five in range(0, len(words)):
                    phrase = phrase.replace('{word1}', words[one]).replace('{word2}', words[two]).replace('{word3}', words[three]).replace('{word4}', words[four]).replace('{word5}', words[five])

                    r = query(phrase)

                    if 'flag' in r:
                        print(r)
                        flag = r['flag']
                        break

                    elif 'message' in r and \
                            isinstance(r['message'], float) and \
                            r['message'] > maxi:
                        maxi = r['message']
                        best_phrase = phrase
                        print("\tbest phrase: ", best_phrase)
                        print("\tscore: ", r['message'])
                    else:
                        pass

print(flag)
