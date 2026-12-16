people = {
    "артем": 14,
    "олег": 19,
    "богдан": 21,
    "сергій": 27,
    "андрій": 30,
}

RED = "\033[0;31m"
GREEN = "\033[0;32m"
RESET = "\033[0;0m"

try:
    name = input(f"{GREEN}Введіть ім'я: {RESET}")
    if name.lower() not in people:
        raise ValueError(f"{RED}ЦЬОГО ІМ'Я НЕМАЄ У СПИСКУ!{RESET}")
    print(f"{GREEN}Вік: {people[name]}{RESET}")

except ValueError as e:
    print(f"{RED}ПОМИЛКА:\n{str(e).upper()}{RESET}")
