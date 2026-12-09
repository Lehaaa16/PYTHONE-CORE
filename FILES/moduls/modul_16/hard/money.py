import json
from typing import TypedDict

try:
    from colorama import just_fix_windows_console
except ImportError:
    def just_fix_windows_console() -> None:
        return None

just_fix_windows_console()

RATES_FILE = "rates_cache.txt"
UAH_CODE = 980


class Color:
    """ANSI escape-коди для оформлення виводу в терміналі."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"


def c(text: str, *styles: str) -> str:
    """Обгортає текст у потрібні ANSI-стилі."""
    if not styles:
        return text
    return f"{''.join(styles)}{text}{Color.RESET}"


CURRENCY_CODES: dict[str, int] = {
    "UAH": 980,
    "USD": 840,
    "EUR": 978,
    "PLN": 985,
    "GBP": 826,
    "CHF": 756,
    "CAD": 124,
    "JPY": 392,
}


class RateRecord(TypedDict, total=False):
    currencyCodeA: int
    currencyCodeB: int
    date: int
    rateBuy: float | int
    rateSell: float | int
    rateCross: float | int


def load_rates_from_txt(filename: str = RATES_FILE) -> tuple[list[RateRecord], str]:
    """Читає збережені курси та час оновлення з текстового файлу."""
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict) or not isinstance(data.get("rates"), list):
        raise ValueError(f"Некоректний формат даних у файлі '{filename}'")

    updated_at = str(data.get("updated_at", "невідомо"))
    rates: list[RateRecord] = data["rates"]
    return rates, updated_at


def get_currency_code(user_input: str) -> int | None:
    """Перетворює літерний або числовий код валюти у числовий код ISO 4217."""
    cleaned = user_input.strip().upper()
    if cleaned in CURRENCY_CODES:
        return CURRENCY_CODES[cleaned]
    if cleaned.isdigit():
        num = int(cleaned)
        if num in CURRENCY_CODES.values():
            return num
    return None


def get_pair_record(rates: list[RateRecord], foreign_code: int) -> RateRecord | None:
    """Шукає запис пари (foreign_code, UAH_CODE)."""
    for item in rates:
        a = item.get("currencyCodeA")
        b = item.get("currencyCodeB")
        if (a == foreign_code and b == UAH_CODE) or (b == foreign_code and a == UAH_CODE):
            return item
    return None


def convert_amount(
        rates: list[RateRecord], amount: float, code_from: int, code_to: int
) -> tuple[float, str] | None:
    """
    Конвертує суму за правилами:
    - X -> UAH: множимо на rateBuy
    - UAH -> UAH: без змін (1.0)
    - UAH -> X: ділимо на rateSell
    - X -> Y (без UAH): X -> UAH (rateBuy) -> Y (ділимо на rateSell цільової валюти)
    """
    if code_from == code_to:
        return amount, "та сама валюта (курс 1.0)"

    if code_to == UAH_CODE:
        record = get_pair_record(rates, code_from)
        raw_buy = record.get("rateBuy") if record is not None else None
        if raw_buy is None:
            return None
        rate_buy = float(raw_buy)
        return amount * rate_buy, f"множення на rateBuy ({rate_buy})"

    if code_from == UAH_CODE:
        record = get_pair_record(rates, code_to)
        raw_sell = record.get("rateSell") if record is not None else None
        if raw_sell is None or float(raw_sell) == 0:
            return None
        rate_sell = float(raw_sell)
        return amount / rate_sell, f"ділення на rateSell ({rate_sell})"

    rec_from = get_pair_record(rates, code_from)
    rec_to = get_pair_record(rates, code_to)
    raw_buy_from = rec_from.get("rateBuy") if rec_from is not None else None
    raw_sell_to = rec_to.get("rateSell") if rec_to is not None else None

    if raw_buy_from is None or raw_sell_to is None or float(raw_sell_to) == 0:
        return None

    rate_buy_from = float(raw_buy_from)
    rate_sell_to = float(raw_sell_to)
    in_uah = amount * rate_buy_from
    final_amount = in_uah / rate_sell_to
    details = (
        f"через UAH: {amount:.2f} * rateBuy({rate_buy_from}) = {in_uah:.2f} UAH, "
        f"потім / rateSell({rate_sell_to})"
    )
    return final_amount, details


def print_header() -> None:
    """Малює красиву шапку конвертера."""
    line = c("=" * 52, Color.CYAN)
    print(line)
    print(c("   MONOBANK КОНВЕРТЕР ВАЛЮТ (WHILE-МЕНЮ)", Color.BOLD, Color.CYAN))
    print(line)


def main() -> None:
    print_header()
    print(c(f"Читаю курси валют із '{RATES_FILE}'...", Color.DIM))
    try:
        rates, updated_at = load_rates_from_txt()
        print(
            c(f"✔ Готово! Записів: {len(rates)} (оновлено: {updated_at})\n", Color.GREEN, Color.BOLD)
        )
    except Exception as exc:
        print(
            c(
                f"✖ Не вдалося прочитати '{RATES_FILE}': {exc}\n"
                f"Спочатку запусти 'save_rates.py', щоб створити файл із курсами.",
                Color.RED,
                Color.BOLD,
            )
        )
        return

    print(
        c("Доступні валюти: ", Color.BOLD)
        + c(", ".join(CURRENCY_CODES.keys()), Color.YELLOW)
    )
    print(
        c("Команди: ", Color.BOLD)
        + c("'reload'", Color.CYAN)
        + f" — перечитати '{RATES_FILE}', "
        + c("'exit' / '0'", Color.CYAN)
        + " — вихід.\n"
    )

    while True:
        from_raw = input(c("З якої валюти переводимо? (або 'exit'): ", Color.BLUE, Color.BOLD)).strip()
        if from_raw.lower() in {"exit", "quit", "0", "вихід"}:
            print(c("\nБувай! Гарного дня 👋", Color.MAGENTA, Color.BOLD))
            break
        if from_raw.lower() == "reload":
            try:
                rates, updated_at = load_rates_from_txt()
                print(c(f"✔ Перечитано з файлу! Оновлено: {updated_at}\n", Color.GREEN))
            except Exception as exc:
                print(c(f"✖ Не вдалося перечитати файл: {exc}\n", Color.RED))
            continue

        code_from = get_currency_code(from_raw)
        if code_from is None:
            print(
                c("✖ Невідомий код валюти. Спробуй ще раз (наприклад: UAH, USD, EUR, PLN).\n", Color.RED)
            )
            continue

        to_raw = input(c("У яку валюту переводимо?: ", Color.BLUE, Color.BOLD)).strip()
        if to_raw.lower() in {"exit", "quit", "0", "вихід"}:
            print(c("\nБувай! Гарного дня 👋", Color.MAGENTA, Color.BOLD))
            break

        code_to = get_currency_code(to_raw)
        if code_to is None:
            print(
                c("✖ Невідомий код валюти. Спробуй ще раз (наприклад: UAH, USD, EUR, PLN).\n", Color.RED)
            )
            continue

        amount_raw = (
            input(c("Яку суму переводимо?: ", Color.BLUE, Color.BOLD)).strip().replace(",", ".")
        )
        try:
            amount = float(amount_raw)
            if amount < 0:
                print(c("✖ Сума не може бути від'ємною.\n", Color.RED))
                continue
        except ValueError:
            print(c("✖ Введи коректне число, наприклад 100 або 25.5.\n", Color.RED))
            continue

        converted = convert_amount(rates, amount, code_from, code_to)
        if converted is None:
            print(
                c(
                    f"✖ Не вдалося знайти потрібні курси (rateBuy / rateSell) для "
                    f"{from_raw.upper()} -> {to_raw.upper()}.\n",
                    Color.YELLOW,
                )
            )
            continue

        result, info = converted
        print(c("-" * 52, Color.DIM))
        print(
            c("Результат: ", Color.BOLD)
            + c(f"{amount:.2f} {from_raw.upper()}", Color.YELLOW, Color.BOLD)
            + " = "
            + c(f"{result:.2f} {to_raw.upper()}", Color.GREEN, Color.BOLD)
        )
        print(c(f"Формула: {info}", Color.DIM))
        print(c("-" * 52 + "\n", Color.DIM))


if __name__ == "__main__":
    main()
