def SprawdźNawiasy():
    s = "(()„«))"
    brackets = {
        '(': ')',
        '„': '”',
        '»': '«',
    }
    stack = []
    correct = True
    for char in s:
        if char in brackets.keys():
            stack.append(char)
        elif char in brackets.values():
            if len(stack) == 0:
                print(f"Nieprawidłowe nawiasy: {char}")
                correct = False
                continue
            last = stack.pop()
            if brackets[last] != char:
                print(f"Nieprawidlowe nawiasy: Oczekiwano {brackets[last]} dla {last} a otrzymano {char}")
                correct = False

    for char in stack:
        correct = False
        print(f"Niedomkniety nawias: {char}")

    if correct:
        print("Nawiasy prawidłowe")
    return correct
