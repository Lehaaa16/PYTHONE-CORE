import os
import subprocess
import sys
import time
from collections import defaultdict, deque

from langcodes import Language, tag_is_valid
from wordfreq import top_n_list, word_frequency

if os.name == "nt":
    subprocess.run(
        ["cmd", "/c", "rem"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )

# ANSI-коди оформлення
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
BLUE = "\033[94m"

DEFAULT_LANG = "uk"
WORDFREQ_ERRORS = (LookupError, ValueError, KeyError, TypeError, OSError)


def resolve_language(default_lang: str = DEFAULT_LANG) -> str:
    """Перевіряє введений код мови; при некоректному вводі повертає стандартну мову."""
    raw = input(
        f"{BOLD}Код мови (наприклад, uk або en) [{default_lang}]: {RESET}"
    ).strip().lower()

    chosen_lang = default_lang
    used_fallback = False

    if not raw:
        chosen_lang = default_lang
    elif not raw.isascii() or not tag_is_valid(raw):
        used_fallback = True
    else:
        try:
            lang_obj = Language.get(raw)
            normalized = (lang_obj.language or "").lower()
            if not normalized or len(normalized) not in (2, 3):
                used_fallback = True
            else:
                word_frequency("a", normalized)
                top_n_list(normalized, 1)
                chosen_lang = normalized
        except WORDFREQ_ERRORS:
            used_fallback = True

    if used_fallback:
        print(
            f"{YELLOW}Некоректний або непідтримуваний код мови '{raw}'. "
            f"Обрано мову за замовчуванням: {BOLD}{default_lang}{RESET}"
        )
    else:
        print(f"{GREEN}Обрано мову:{RESET} {BOLD}{chosen_lang}{RESET}")

    return chosen_lang


def word_exists(word: str, lang: str) -> bool:
    """Перевіряє існування слова через частотний словник бібліотеки wordfreq."""
    try:
        return word_frequency(word, lang) > 0.0
    except WORDFREQ_ERRORS:
        return False


def build_candidates(length: int, lang: str, limit: int = 50000) -> set[str]:
    """Отримує слова заданої довжини напряму з wordfreq."""
    try:
        words = top_n_list(lang, limit)
    except WORDFREQ_ERRORS:
        words = []
    return {
        w.strip().lower()
        for w in words
        if len(w.strip()) == length and w.strip().isalpha()
    }


def diff_by_one(w1: str, w2: str) -> bool:
    """Перевіряє, чи два слова однакової довжини відрізняються рівно на 1 літеру."""
    if len(w1) != len(w2):
        return False
    return sum(1 for a, b in zip(w1, w2) if a != b) == 1


def find_shortest_path(start: str, end: str, lang: str) -> list[str] | None:
    """Знаходить найкоротший маршрут через BFS на базі слів із wordfreq."""
    if start == end:
        return [start]

    candidates = build_candidates(len(start), lang)
    candidates.add(start)
    candidates.add(end)

    buckets: dict[str, list[str]] = defaultdict(list)
    for word in candidates:
        for i in range(len(word)):
            pattern = f"{word[:i]}*{word[i + 1:]}"
            buckets[pattern].append(word)

    queue: deque[tuple[str, list[str]]] = deque([(start, [start])])
    visited: set[str] = {start}

    while queue:
        current, path = queue.popleft()
        for i in range(len(current)):
            pattern = f"{current[:i]}*{current[i + 1:]}"
            for neighbor in buckets[pattern]:
                if neighbor == end:
                    return [*path, neighbor]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, [*path, neighbor]))

    return None


def format_path(path: list[str], mid_color: str = GREEN) -> str:
    """Форматує ланцюжок слів з ANSI-кольорами."""
    formatted: list[str] = []
    for idx, word in enumerate(path):
        if idx == 0:
            formatted.append(f"{BOLD}{CYAN}{word}{RESET}")
        elif idx == len(path) - 1:
            formatted.append(f"{BOLD}{MAGENTA}{word}{RESET}")
        else:
            formatted.append(f"{mid_color}{word}{RESET}")
    return f" {DIM}->{RESET} ".join(formatted)


def format_duration(seconds: float) -> str:
    """Форматує витрачений час."""
    minutes = int(seconds // 60)
    secs = seconds % 60
    if minutes > 0:
        return f"{minutes} хв {secs:.1f} с"
    return f"{secs:.2f} с"


def print_summary(
        title: str,
        header_color: str,
        elapsed: float,
        moves: int,
        route: list[str],
        shortest_path: list[str],
        lang: str,
) -> None:
    """Виводить підсумкову статистику гри (для фінішу або дострокового виходу)."""
    best_moves = len(shortest_path) - 1

    print(f"\n{BOLD}{header_color}{'=' * 54}{RESET}")
    print(f"{BOLD}{header_color}{title}{RESET}")
    print(f"{BOLD}{header_color}{'=' * 54}{RESET}")
    print(f"{BOLD}Обрана мова:{RESET}        {CYAN}{lang}{RESET}")
    print(f"{BOLD}Час гри:{RESET}            {YELLOW}{format_duration(elapsed)}{RESET}")
    print(f"{BOLD}Кількість ходів:{RESET}    {BLUE}{moves}{RESET}")
    print(f"{BOLD}Ваш маршрут:{RESET}        {format_path(route, mid_color=GREEN)}")
    print(f"\n{BOLD}Найшвидший маршрут ({best_moves} ходів):{RESET}")
    print(f"  {format_path(shortest_path, mid_color=YELLOW)}")


def print_header() -> None:
    print(f"\n{BOLD}{CYAN}{'=' * 54}{RESET}")
    print(f"{BOLD}{CYAN}              ГРА «СХОДИ СЛІВ» (wordfreq){RESET}")
    print(f"{BOLD}{CYAN}{'=' * 54}{RESET}")
    print(f"{DIM}Змінюй по 1 літері за хід. Перевірка слів працює через wordfreq.{RESET}\n")


def prompt_start_word(lang: str) -> str:
    """Запитує та одразу перевіряє перше слово."""
    while True:
        start_word = input(f"\n{BOLD}{CYAN}Перше слово:{RESET} ").strip().lower()
        if not start_word.isalpha():
            print(f"{RED}Помилка: введіть лише літери без пробілів і символів.{RESET}")
            continue
        if not word_exists(start_word, lang):
            print(f"{RED}Слова '{start_word}' немає в словнику wordfreq ('{lang}').{RESET}")
            continue
        return start_word
    raise AssertionError("Unreachable")


def prompt_end_word(start_word: str, lang: str) -> tuple[bool, str]:
    """Запитує друге слово та перевіряє його довжину й існування.

    Повертає False, "" якщо треба ввести перше слово заново.
    """
    while True:
        end_word = input(f"{BOLD}{MAGENTA}Друге слово:{RESET} ").strip().lower()
        if not end_word.isalpha():
            print(f"{RED}Помилка: введіть лише літери без пробілів і символів.{RESET}")
            continue
        if len(start_word) != len(end_word):
            print(
                f"{RED}Помилка: слова мають бути однакової довжини "
                f"({len(start_word)} != {len(end_word)}). Введіть пару ще раз.{RESET}"
            )
            return False, ""
        if not word_exists(end_word, lang):
            print(f"{RED}Слова '{end_word}' немає в словнику wordfreq ('{lang}').{RESET}")
            continue
        return True, end_word
    raise AssertionError("Unreachable")


def prompt_word_pair(lang: str) -> tuple[str, str, list[str]]:
    """Запитує валідну пару слів та знаходить найкоротший маршрут між ними."""
    while True:
        start_word = prompt_start_word(lang)
        is_valid_end, end_word = prompt_end_word(start_word, lang)
        if not is_valid_end:
            continue

        found_path = find_shortest_path(start_word, end_word, lang)
        if found_path is None:
            print(
                f"{YELLOW}Між '{start_word}' і '{end_word}' не знайдено ланцюжка "
                f"в обраному зрізі словника. Спробуйте інші слова.{RESET}"
            )
            continue

        return start_word, end_word, found_path
    raise AssertionError("Unreachable")


def run_ladder_loop(
        start_word: str,
        end_word: str,
        shortest_path: list[str],
        lang: str,
) -> None:
    """Запускає основний ігровий цикл переходів між словами."""
    print(
        f"\n{GREEN}Починаємо!{RESET} Мова: {BOLD}{lang}{RESET} | "
        f"Мета: {format_path([start_word, end_word])}"
    )
    print(f"{DIM}Введи 'вихід' або 'exit', щоб завершити гру достроково.{RESET}\n")

    current_word = start_word
    route: list[str] = [start_word]
    moves = 0
    t0 = time.perf_counter()

    while current_word != end_word:
        step_input = input(
            f"{BOLD}Хід {moves + 1}{RESET} "
            f"[{CYAN}{current_word}{RESET} {DIM}->{RESET} {MAGENTA}{end_word}{RESET}]: "
        ).strip().lower()

        if step_input in ("вихід", "exit", "quit"):
            elapsed = time.perf_counter() - t0
            print_summary(
                title="              ГРУ ЗАВЕРШЕНО ДОСТРОКОВО",
                header_color=YELLOW,
                elapsed=elapsed,
                moves=moves,
                route=route,
                shortest_path=shortest_path,
                lang=lang,
            )
            return

        if not step_input.isalpha():
            print(f"{RED}Помилка: слово має складатися лише з літер.{RESET}")
            continue

        if len(step_input) != len(current_word):
            print(
                f"{RED}Помилка: довжина має бути {len(current_word)} літер.{RESET}"
            )
            continue

        if not diff_by_one(current_word, step_input):
            print(
                f"{RED}Помилка: '{step_input}' має відрізнятися від '{current_word}' "
                f"рівно на 1 літеру.{RESET}"
            )
            continue

        if not word_exists(step_input, lang):
            print(f"{RED}Слова '{step_input}' немає в базі wordfreq.{RESET}")
            continue

        current_word = step_input
        route.append(current_word)
        moves += 1
        print(f"  {GREEN}Ок!{RESET} Поточний маршрут: {format_path(route)}")

    elapsed = time.perf_counter() - t0
    print_summary(
        title="                 ФІНІШ! ЦІЛЬ ДОСЯГНУТО!",
        header_color=GREEN,
        elapsed=elapsed,
        moves=moves,
        route=route,
        shortest_path=shortest_path,
        lang=lang,
    )


def play_game() -> None:
    print_header()
    lang = resolve_language(DEFAULT_LANG)
    start_word, end_word, shortest_path = prompt_word_pair(lang)
    run_ladder_loop(start_word, end_word, shortest_path, lang)


if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Вихід із гри.{RESET}")
        sys.exit(0)
