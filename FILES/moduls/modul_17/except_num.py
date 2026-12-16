RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
BLUE = "\033[34m"

try:
    raw = input(f"{GREEN}Введіть число: {RESET}").strip().replace(",", ".")
    num = int(float(raw))
    print(f"{BLUE}Число: {num}{RESET}")
except ValueError as E:
    print(f"{RED}ПОМИЛКА!\n{str(E).upper()}{RESET}")
