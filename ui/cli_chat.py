def get_user_input() -> str:
    """
    Поддерживает многострочный ввод.
    Ответ считается завершённым при вводе пустой строки.
    """

    print("\n(Введите ответ. Для завершения — пустая строка)\n")

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break

        # Пустая строка — конец ответа
        if line.strip() == "":
            break

        lines.append(line)

    return "\n".join(lines)
