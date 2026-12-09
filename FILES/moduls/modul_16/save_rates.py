from datetime import datetime
import json
from typing import TypedDict
import requests

MONOBANK_URL = "https://api.monobank.ua/bank/currency"
RATES_FILE = "rates_cache.txt"


class RateRecord(TypedDict, total=False):
    currencyCodeA: int
    currencyCodeB: int
    date: int
    rateBuy: float | int
    rateSell: float | int
    rateCross: float | int


def fetch_rates() -> list[RateRecord]:
    """Завантажує список курсів валют з API Monobank."""
    response = requests.get(MONOBANK_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise ValueError("Неочікуваний формат відповіді від API")
    return data


def save_rates_to_txt(rates: list[RateRecord], filename: str = RATES_FILE) -> None:
    """Зберігає курси та час оновлення у текстовий файл."""
    payload = {
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "rates": rates,
    }
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(payload, file, ensure_ascii=False, indent=2)


def main() -> None:
    print(f"Завантажую курси з {MONOBANK_URL}...")
    try:
        rates = fetch_rates()
        save_rates_to_txt(rates)
        print(f"Готово! Збережено {len(rates)} записів у файл '{RATES_FILE}'.")
    except requests.HTTPError as exc:
        if exc.response is not None and exc.response.status_code == 429:
            print("Забагато запитів (429). Зачекай кілька хвилин і спробуй ще раз.")
        else:
            print(f"HTTP помилка при завантаженні курсів: {exc}")
    except Exception as exc:
        print(f"Помилка при збереженні курсів: {exc}")


if __name__ == "__main__":
    main()