import random

RESET = "\033[0m"  # Скидання кольору
GRAY = "\033[90m"  # темно-сірий
RED = "\033[91m"  # червоний
ORANGE = "\033[33m"  # помаранчевий
YELLOW = "\033[93m"  # жовтий
GREEN = "\033[92m"  # зелений
CYAN = "\033[96m"  # блакитний
BLUE = "\033[94m"  # синій
MAGENTA = "\033[95m"  # рожевий

w_l = ["orange", "peach", "banana", "pear", "grape", "pineapple", "apple"]

word = random.choice(w_l)
txt = ["_"] * len(word)

while "_" in txt:
    print(ORANGE + "".join(txt))
    guess = input(f"{MAGENTA}Введіть букву: {RESET}").lower()

    for i in range(len(word)):
        if word[i] == guess:
            txt[i] = guess

print(f"{GREEN}Ви перемогли! Слово: {word}{RESET}")
