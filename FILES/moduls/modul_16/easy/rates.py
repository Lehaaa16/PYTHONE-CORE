import json
import requests

MAGENTA = "\033[35m"
BLUE = "\033[34m"
RESET = "\033[0m"

UAH = 980
CODES = [840, 978]  # 840 — USD, 978 — EUR

rates = requests.get("https://api.monobank.ua/bank/currency", timeout=10).json()

selected_rates = []
for item in rates:
    a = item.get("currencyCodeA")
    b = item.get("currencyCodeB")

    if (a == UAH and b in CODES) or (b == UAH and a in CODES):
        selected_rates.append(item)

with open("rates.txt", "w", encoding="utf-8") as file:
    json.dump(selected_rates, file, ensure_ascii=False, indent=2)

print(f"{MAGENTA}Записи успішно збережено в {BLUE}rates.txt! {RESET}")
