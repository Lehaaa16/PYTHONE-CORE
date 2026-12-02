RED = '\033[91m'
ORANGE = '\033[38;5;208m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'
MAGENTA = '\033[35m'
GREY = '\033[37m'


def check_password(p):
    if not p:
        return f"{GREY}Пароль не введено!{RESET}"

    spec_sym = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    has_length = len(p) >= 8
    has_digit = any(c.isdigit() for c in p)
    has_upper = any(c.isupper() for c in p)
    has_lower = any(c.islower() for c in p)
    has_spec = any(c in spec_sym for c in p)

    missed = []
    if not has_length:
        missed.append("мінімум 8 символів")
    if not has_digit:
        missed.append("цифру")
    if not has_upper:
        missed.append("велику літеру")
    if not has_lower:
        missed.append("малу літеру")
    if not has_spec:
        missed.append("спеціальний символ")

    s = sum([has_length, has_digit, has_upper, has_lower, has_spec])

    if s == 1:
        status = f"{RED}Немічний пароль{RESET}"
    elif s == 2:
        status = f"{ORANGE}Слабкий пароль{RESET}"
    elif s == 3:
        status = f"{YELLOW}Нормальний пароль{RESET}"
    elif s == 4:
        status = f"{GREEN}Сильний пароль{RESET}"
    elif s == 5:
        status = f"{BLUE}Неймовірний пароль{RESET}"
    else:
        status = f"{GREY}Невідомо{RESET}"

    result = f"Статус: {status}"

    if missed:
        result += f"\n\t{MAGENTA}Що варто додати: {', '.join(missed)}{RESET}"

    return result


while True:
    print(check_password(input("Введіть пароль: ")))
    print("-" * 30,"\n")
