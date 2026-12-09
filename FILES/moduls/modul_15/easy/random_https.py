import requests
from deep_translator import MyMemoryTranslator

word = requests.get('https://random-word-api.herokuapp.com/word').json()[0]

translation = MyMemoryTranslator(source='en-US', target='uk-UA').translate(word)

result = f"{word} — {translation}"
print(result)

with open("words.txt", "a", encoding="utf-8") as file:
    file.write(result + "\n")
