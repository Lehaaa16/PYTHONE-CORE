RED = "\033[91m"
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"

result = []


def divider(a, b):
    if a < b:
        raise ValueError("first value must not be less than second value")
    if b > 100:
        raise IndexError("second value out of range (must be <= 100)")
    return a / b


data = {10: 2, 2: 5, "123": 4, 18: 0, (): 15, 8: 4, 160: 150}

for key in data:
    try:
        res = divider(key, data[key])  # type: ignore
        result.append(res)
    except ValueError as E:
        print(f"{GREEN}{key}/{data[key]}:{RESET} {RED}ValueError - {E}{RESET}")
    except IndexError as E:
        print(f"{GREEN}{key}/{data[key]}:{RESET} {RED}IndexError - {E}{RESET}")
    except TypeError as E:
        print(f"{GREEN}{key}/{data[key]}:{RESET} {RED}TypeError - {E}{RESET}")
    except ZeroDivisionError as E:
        print(f"{GREEN}{key}/{data[key]}:{RESET} {RED}ZeroDivisionError - {E}{RESET}")
    except KeyError as E:
        print(f"{GREEN}{key}:{RESET} {RED}KeyError - {E}{RESET}")

print(f"{GREEN}Result:{RESET} {BLUE}{result}{RESET}")
