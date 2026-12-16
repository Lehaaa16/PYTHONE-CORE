import math

RED = "\033[31m"
GREEN = "\033[32m"
BLUE = "\033[34m"
RESET = "\033[0m"

try:
    func_name = input(f"{GREEN}Введіть функцію з бібліотеки \'math\': {RESET}").strip()
    func = getattr(math, func_name)
    num = float(input(f"{GREEN}Введіть число: {RESET}").strip().replace(",", "."))
    print(func(num))

except AttributeError as AE:
    print(f"{RED}ПОМИЛКА: {AE}{RESET}")
except ValueError as VE:
    print(f"{RED}ПОМИЛКА!: {VE}{RESET}")
