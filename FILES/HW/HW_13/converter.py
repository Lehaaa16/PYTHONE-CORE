import json

# ANSI-кольори
RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"

VALID_CURRENCIES = {"EUR", "USD", "UAH"}

with open("rates.txt", "r", encoding="utf-8") as f:
    currencies = json.load(f)

print(f"{CYAN}{BOLD}Конвертер валют запущено, введіть 'exit' для виходу{RESET}")

while True:
    c_from = input(f"\n{YELLOW}Початкова валюта (EUR, USD, UAH): {RESET}").strip().upper()
    if c_from == "EXIT":
        print(f"{CYAN}До зустрічі!{RESET}")
        break
    if c_from not in VALID_CURRENCIES:
        print(f"{RED}Помилка: невідома валюта '{c_from}', оберіть EUR, USD або UAH{RESET}")
        continue

    c_to = input(f"{YELLOW}Кінцева валюта (EUR, USD, UAH): {RESET}").strip().upper()
    if c_to == "EXIT":
        print(f"{CYAN}До зустрічі!{RESET}")
        break
    if c_to not in VALID_CURRENCIES:
        print(f"{RED}Помилка: невідома валюта '{c_to}', оберіть EUR, USD або UAH{RESET}")
        continue

    amount_raw = input(f"{YELLOW}Сума: {RESET}").strip()
    if amount_raw.lower() == "exit":
        print(f"{CYAN}До зустрічі!{RESET}")
        break

    try:
        amount = float(amount_raw.replace(",", "."))
        if amount <= 0:
            print(f"{RED}Помилка: сума має бути більшою за нуль{RESET}")
            continue
    except ValueError:
        print(f"{RED}Помилка: '{amount_raw}' - це не число{RESET}")
        continue

    if c_from == c_to:
        print(f"{GREEN}Результат: {amount} {c_from}{RESET}")
    elif c_from == "UAH":
        price = currencies[c_to]["sell"]
        print(f"{GREEN}Результат: {amount / round(price, 2)} {c_to}{RESET}")
    elif c_to == "UAH":
        price = currencies[c_from]["buy"]
        print(f"{GREEN}Результат: {amount * round(price, 2)} {c_to}{RESET}")
    else:
        print(f"{CYAN}implementing...{RESET}")
