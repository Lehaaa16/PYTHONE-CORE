RESET = "\033[0m"
RED = "\033[0;31m"
GREEN = "\033[0;32m"
BLUE = "\033[0;34m"

try:
    a = float(input(f"{GREEN}Введіть а: {RESET}"))
    b = float(input(f"{GREEN}Введіть b: {RESET}"))
    print(f"{BLUE}a / b = {a / b}{RESET}")
except (ValueError, ZeroDivisionError) as E:
    print(f"{RED}ПОМИЛКА!\n"
          f"{str(E).upper()}{RESET}")
