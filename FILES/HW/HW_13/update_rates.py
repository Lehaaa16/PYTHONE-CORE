import json
import requests

currencies = {}

response = requests.get("https://api.monobank.ua/bank/currency")
if response.status_code == 200:
    data = response.json()
    for item in data:
        if item.get("currencyCodeA") == 840 and item.get("currencyCodeB") == 980:
            currencies["USD"] = {"buy": item["rateBuy"], "sell": item["rateSell"]}
        elif item.get("currencyCodeA") == 978 and item.get("currencyCodeB") == 980:
            currencies["EUR"] = {"buy": item["rateBuy"], "sell": item["rateSell"]}

    with open("rates.txt", "w", encoding="utf-8") as f:
        json.dump(currencies, f, indent=4)

    print("Курси збережено у rates.txt")
else:
    print("Помилка запиту:", response.status_code)