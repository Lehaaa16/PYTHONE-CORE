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

print(f"{CYAN}{BOLD}Конвертер валют запущено. Введіть 'exit' для виходу.{RESET}")

while True:
    c_from = input(f"\n{YELLOW}from (EUR, USD, UAH): {RESET}").strip().upper()
    if c_from == "EXIT":
        print(f"{CYAN}До зустрічі!{RESET}")
        break
    if c_from not in VALID_CURRENCIES:
        print(f"{RED}Помилка: невідома валюта '{c_from}'. Оберіть EUR, USD або UAH.{RESET}")
        continue

    c_to = input(f"{YELLOW}to (EUR, USD, UAH): {RESET}").strip().upper()
    if c_to == "EXIT":
        print(f"{CYAN}До зустрічі!{RESET}")
        break
    if c_to not in VALID_CURRENCIES:
        print(f"{RED}Помилка: невідома валюта '{c_to}'. Оберіть EUR, USD або UAH.{RESET}")
        continue

    amount_raw = input(f"{YELLOW}amount: {RESET}").strip()
    if amount_raw.lower() == "exit":
        print(f"{CYAN}До зустрічі!{RESET}")
        break

    try:
        amount = float(amount_raw.replace(",", "."))
        if amount <= 0:
            print(f"{RED}Помилка: сума має бути більшою за нуль.{RESET}")
            continue
    except ValueError:
        print(f"{RED}Помилка: '{amount_raw}' — це не число.{RESET}")
        continue

    if c_from == c_to:
        print(f"{GREEN}Результат: {round(amount, 2)} {c_from}{RESET}")
    elif c_from == "UAH":
        price = currencies[c_to]["sell"]
        result = round(amount / price, 2)
        print(f"{GREEN}Результат: {result} {c_to}{RESET}")
    elif c_to == "UAH":
        price = currencies[c_from]["buy"]
        result = round(amount * price, 2)
        print(f"{GREEN}Результат: {result} {c_to}{RESET}")
    else:
        uah_amount = amount * currencies[c_from]["buy"]
        result = round(uah_amount / currencies[c_to]["sell"], 2)
        print(f"{GREEN}Результат: {result} {c_to}{RESET}")