from random_word import RandomWords

RESET = "\033[0m"  # Скидання кольору
RED = "\033[91m"  # червоний
ORANGE = "\033[33m"  # помаранчевий
YELLOW = "\033[93m"  # жовтий
GREEN = "\033[92m"  # зелений
CYAN = "\033[96m"  # блакитний
MAGENTA = "\033[95m"  # рожевий

att = 0
word = RandomWords().get_random_word().lower()

while not word or not word.isalpha():
    word = RandomWords().get_random_word().lower()

txt = ["_"] * len(word)

while "_" in txt:
    print(f"{ORANGE}{' '.join(txt)}{RESET}")
    guess = input(f"{MAGENTA}Введіть букву: {RESET}").lower()
    if not guess.isalpha() or len(guess) != 1:
        print(f"{RED}Помилка введення!{RESET}")
        continue
    for i in range(len(word)):
        if word[i] == guess:
            txt[i] = guess
    att += 1
print(f"\n{GREEN}Ви перемогли! Слово: {YELLOW}{word}{RESET}")
print(f"{GREEN}Кількість спроб: {CYAN}{att}{RESET}")
