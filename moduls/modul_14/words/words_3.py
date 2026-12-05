from datetime import datetime
import os
import random
from random_word import RandomWords

RESET = "\033[0m"  # Скидання кольору
RED = "\033[91m"  # червоний
ORANGE = "\033[33m"  # помаранчевий
YELLOW = "\033[93m"  # жовтий
GREEN = "\033[92m"  # зелений
CYAN = "\033[96m"  # блакитний
MAGENTA = "\033[95m"  # рожевий

CATEGORIES = {
    "1": {"name": "Fruits", "words": ["apple", "banana", "orange", "grape", "mango", "pineapple", "peach"]},
    "2": {"name": "Vegetables", "words": ["carrot", "potato", "tomato", "cucumber", "onion", "pepper", "garlic"]},
    "3": {"name": "Cars", "words": ["toyota", "bmw", "audi", "tesla", "ford", "honda", "porsche"]},
    "4": {"name": "Animals", "words": ["tiger", "elephant", "monkey", "giraffe", "zebra", "lion", "rabbit"]}
}

FILENAME = "highscores.txt"

print(f"{CYAN}=== ГРА 'ВГАДАЙ СЛОВО' ==={RESET}")

# Вибір режиму: випадкові слова чи категорії
print(f"\n{YELLOW}Оберіть режим гри:{RESET}")
print(f"{CYAN}1.{RESET} Випадкові слова (RandomWords)")
print(f"{CYAN}2.{RESET} Категорії слів")

mode = input(f"{MAGENTA}Ваш вибір (1 або 2): {RESET}").strip()

att = 0

if mode == "2":
    print(f"\n{YELLOW}Оберіть категорію:{RESET}")
    for key, cat in CATEGORIES.items():
        print(f"{CYAN}{key}.{RESET} {cat['name']}")

    cat_choice = input(f"{MAGENTA}Введіть номер категорії: {RESET}").strip()
    if cat_choice in CATEGORIES:
        word = random.choice(CATEGORIES[cat_choice]["words"])
    else:
        print(f"{RED}Невірний вибір, обрано випадкове слово за замовчуванням!{RESET}")
        r = RandomWords()
        while True:
            word = r.get_random_word()
            if word and word.isalpha():
                word = word.lower()
                break
else:
    r = RandomWords()
    while True:
        word = r.get_random_word()
        if word and word.isalpha():
            word = word.lower()
            break

txt = ["_"] * len(word)

while "_" in txt:
    print(f"\n{ORANGE}{' '.join(txt)}{RESET}")
    guess = input(f"{MAGENTA}Введіть букву: {RESET}").lower()
    if not guess.isalpha() or len(guess) != 1:
        print(f"{RED}Помилка введення! Введіть одну літеру.{RESET}")
        continue

    found = False
    for i in range(len(word)):
        if word[i] == guess:
            txt[i] = guess
            found = True

    att += 1

print(f"\n{GREEN}Ви перемогли! Слово: {YELLOW}{word}{RESET}")
print(f"{GREEN}Кількість спроб: {CYAN}{att}{RESET}")

# Захищений цикл запиту на додавання до таблиці рекордів
while True:
    save_score = input(f"\n{MAGENTA}Бажаєте додати своє ім'я до таблиці рекордів? (так/ні): {RESET}").strip().lower()

    if save_score in ["так", "yes", "y", "т", "пак", "тае"]:
        # Збираємо вже зайняті імена з файлу саме в момент збереження
        existing_names = set()
        if os.path.exists(FILENAME):
            with open(FILENAME, "r", encoding="utf-8") as f:
                for line in f:
                    try:
                        name_part = line.split("|")[0].strip()
                        existing_names.add(name_part.lower())
                    except (IndexError, ValueError):
                        continue

        # Цикл запиту унікального імені
        while True:
            username = input(f"{MAGENTA}Введіть ваше унікальне ім'я: {RESET}").strip()
            if not username:
                print(f"{RED}Ім'я не може бути порожнім!{RESET}")
                continue
            if username.lower() in existing_names:
                print(f"{RED}Це ім'я вже зайняте! Будь ласка, оберіть інше.{RESET}")
            else:
                break

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record_line = f"{username} | Спроб: {att} | Дата: {now}\n"

        # Зберігаємо у файл
        with open(FILENAME, "a", encoding="utf-8") as f:
            f.write(record_line)

        # Читаємо всі рекорди для сортування
        with open(FILENAME, "r", encoding="utf-8") as f:
            lines = f.readlines()

        parsed_records = []
        for line in lines:
            try:
                parts = line.split("|")
                name = parts[0].strip()
                tries_str = parts[1].strip().split(" ")[1]
                tries = int(tries_str)
                parsed_records.append((tries, name, line))
            except (IndexError, ValueError):
                continue

        # Сортуємо за зростанням кількості спроб
        parsed_records.sort(key=lambda x: x[0])

        print(f"\n{CYAN}--- ТАБЛИЦЯ РЕКОРДІВ ---{RESET}")
        user_position = -1
        for idx, (tries, name, line) in enumerate(parsed_records, 1):
            print(f"{YELLOW}{idx}.{RESET} {line.strip()}")
            if name.lower() == username.lower() and now in line and user_position == -1:
                user_position = idx

        if user_position != -1:
            print(f"\n{GREEN}Ваша позиція в рейтингу: {CYAN}#{user_position}{RESET}")
        break

    elif save_score in ["ні", "no", "n", "н"]:
        print(f"{CYAN}До зустрічі!{RESET}")
        break

    else:
        print(f"{RED}Помилка введення! Будь ласка, введіть 'так' або 'ні'.{RESET}")
