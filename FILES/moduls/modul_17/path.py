RESET = "\033[0m"
RED = "\033[0;31m"
GREEN = "\033[0;32m"
BLUE = "\033[0;34m"

path = input(f"{GREEN}Введіть шлях до файлу: {RESET}").strip()

try:
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        print(f"{BLUE}{content}{RESET}")
except FileNotFoundError as FNF:
    print(f"{RED}ПОМИЛКА! {FNF}")
# Шлях для перевірки: C:\Users\Render Station1\PycharmProjects\PYTHONE-CORE\FILES\moduls\modul1\chess_board.py
