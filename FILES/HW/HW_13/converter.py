import json

with open("rates.txt", "r", encoding="utf-8") as f:
    currencies = json.load(f)

while True:
    c_from = input("from (EUR, USD, UAH): ").upper()
    c_to = input("to (EUR, USD, UAH): ").upper()
    amount = int(input("amount: "))

    if c_from == c_to:
        print(f"{amount} {c_from.upper()}")
    elif c_from == 'UAH':
        price = currencies[c_to]["sell"]
        print(f'{amount / price:.2f} {c_to}')
    elif c_to == 'UAH':
        price = currencies[c_from]["buy"]
        print(f'{amount * price:.2f} {c_to}')
    else:
        print('implementing...')