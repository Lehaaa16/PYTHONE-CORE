import random

RED = "\033[0;31m"
GREEN = "\033[0;32m"
BLUE = "\033[0;34m"
RESET = "\033[0m"

# step 2: read file words.txt --> parce to list words = []
with open("words.txt", "r", encoding="utf-8") as file:
    words = file.read().splitlines()

while True:
    # continue? Y/N
    while True:
        ans = input(f"{BLUE}Continue? {GREEN}Y{RESET}/{RED}N{RESET}: ").strip().lower()
        if ans in ("y", "n"):
            break
        print(f"{RED}Введіть нормальну відповідь!{RESET}")

    if ans == "n":
        print(f"{RED}Program termination...{RESET}")
        break
    # show randon word from list: words = []
    word = random.choice(words)
    print(f"{word}")
