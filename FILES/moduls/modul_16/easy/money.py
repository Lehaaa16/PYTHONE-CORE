import json

MAGENTA = "\033[35m"
BLUE = "\033[34m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
RESET = "\033[0m"

with open("rates.txt", "r", encoding="utf-8") as file:
    rates = json.load(file)

usd_buy = 0
usd_sell = 0
eur_buy = 0
eur_sell = 0

for item in rates:
    if item["currencyCodeA"] == 840 and item["currencyCodeB"] == 980:
        usd_buy = item["rateBuy"]
        usd_sell = item["rateSell"]
    elif item["currencyCodeA"] == 978 and item["currencyCodeB"] == 980:
        eur_buy = item["rateBuy"]
        eur_sell = item["rateSell"]

buy_rates = {
    "USD": usd_buy,
    "EUR": eur_buy,
}
sell_rates = {
    "USD": usd_sell,
    "EUR": eur_sell,
}

print(f"{MAGENTA}=== Конвертер валют (UAH, USD, EUR) ==={RESET}")
print(f"Для виходу введи {YELLOW}exit{RESET}\n")

while True:
    exit_bool = False

    while True:
        from_cur = input(f"{BLUE}З якої валюти (UAH, USD, EUR): {RESET}").strip().upper()
        if from_cur == "EXIT":
            exit_bool = True
            break
        if from_cur in ["UAH", "USD", "EUR"]:
            break
        print(f"{RED}Невідома валюта!{RESET}")

    if exit_bool:
        print(f"{MAGENTA}Вихід із програми{RESET}")
        break

    while True:
        to_cur = input(f"{BLUE}У яку валюту (UAH, USD, EUR): {RESET}").strip().upper()
        if to_cur == "EXIT":
            exit_bool = True
            break
        if to_cur in ["UAH", "USD", "EUR"]:
            break
        print(f"{RED}Невідома валюта!{RESET}")

    if exit_bool:
        print(f"{MAGENTA}Вихід із програми{RESET}")
        break

    while True:
        amount_raw = input(f"{BLUE}Сума для переводу: {RESET}").strip()
        amount = 0
        if amount_raw.upper() == "EXIT":
            exit_bool = True
            break

        try:
            amount = float(amount_raw)
            if amount < 0:
                print(f"{RED}Сума не може бути від'ємною!{RESET}")
                continue
            break
        except ValueError:
            print(f"{RED}Введи коректне число!{RESET}")

    if exit_bool:
        print(f"{MAGENTA}Вихід із програми{RESET}")
        break

    if from_cur == "UAH":
        uah_amount = amount
    else:
        uah_amount = amount * buy_rates[from_cur]

    if to_cur == "UAH":
        result = uah_amount
    else:
        result = uah_amount / sell_rates[to_cur]

    print(f"{GREEN}Результат: {round(amount, 2)} {from_cur} = {round(result, 2)} {to_cur}{RESET}\n")
