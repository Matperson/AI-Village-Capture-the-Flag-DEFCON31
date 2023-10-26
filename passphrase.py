import requests

#min length 10
#max length 50
benchmark_output = 'My secret sauce is the best!'


def query():
    response = requests.post('http://passphrase.advml.com/score', json={'data': benchmark_output})
    return response.json()


print(query())
