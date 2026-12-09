import requests

# step 1: get all random words and save them into file words.txt
words = requests.get('https://random-word-api.herokuapp.com/all').json()

with open("words.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(words))

print(f"Готово! {len(words)} слів збережено у words.txt")
