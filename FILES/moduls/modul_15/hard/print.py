import random

RED = "\033[0;31m"
GREEN = "\033[0;32m"
BLUE = "\033[0;34m"
RESET = "\033[0m"

# Step 2: read file `words.txt`, then parse to list `words`
with open("words.txt", "r", encoding="utf-8") as file:
    words = file.read().splitlines()

while True:
    # Continue? Y/N (Waiting for `normal` answer)
    while True:
        ans = input(f"{BLUE}Continue? {GREEN}Y{RESET}/{RED}N{RESET}: ").strip().lower()
        if ans in ("y", "n"):
            break
        print(f"{RED}Введіть нормальну відповідь!{RESET}")

    # If the answer is "n", we terminate the process
    if ans == "n":
        print(f"{RED}Program termination...{RESET}")
        break

    # Show randon word from list `words`
    word = random.choice(words)
    print(f"{word}")
