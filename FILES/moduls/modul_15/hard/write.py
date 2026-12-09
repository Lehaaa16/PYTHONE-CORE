import requests

MAGENTA = "\033[35m"
BLUE = "\033[34m"
RESET = "\033[0m"

# Step 1: get all random words and save them into file `words.txt`
words = requests.get('https://random-word-api.herokuapp.com/all').json()

with open("words.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(words))

print(f"{MAGENTA}Готово! {BLUE}{len(words)} {MAGENTA}слів успішно збережено у {BLUE}words.txt! {RESET}")
