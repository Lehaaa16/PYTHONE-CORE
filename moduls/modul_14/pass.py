RED = '\033[91m'
ORANGE = '\033[38;5;208m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'


def check_password(p):
    spec_sym = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    s = 0
    if p == "":
        return "Пароль не введен!"
    else:
        if len(p) >= 8:
            s += 1
        if any(c.isdigit() for c in p):
            s += 1
        if any(c.isupper() for c in p):
            s += 1
        if any(c.islower() for c in p):
            s += 1
        if any(c in spec_sym for c in p):
            s += 1
    if s == 1:
        return f"{RED}Немічний пароль{RESET}"
    elif s == 2:
        return f"{ORANGE}Слабкий пароль{RESET}"
    elif s == 3:
        return f"{YELLOW}Нормальний пароль{RESET}"
    elif s == 4:
        return f"{GREEN}Сильний пароль{RESET}"
    elif s == 5:
        return f"{BLUE}Неймовірний пароль{RESET}"
    else:
        return None


while True:
    print(check_password(input("Введіть пароль: ")))
