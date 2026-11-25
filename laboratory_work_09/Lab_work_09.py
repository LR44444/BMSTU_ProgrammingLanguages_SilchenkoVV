import re

TASKS = [
    (1, "дата дд.мм.гг или дд.мм.гггг",
     r"(?<![0-9.])(?:0[1-9]|[12][0-9]|3[01])\.(?:0[1-9]|1[0-2])\."
     r"(?:[0-9]{4}|[0-9]{2})(?![0-9])"),
    (2, "время чч.мм или чч:мм",
     r"(?<![0-9.:])(?:[01]?[0-9]|2[0-3])[:.][0-5][0-9](?![0-9]|[.:][0-9])"),
    (3, "целое число (со знаком и без)",
     r"(?<![\w.,])[-+]?[0-9]+(?!\w|[.,][0-9])"),
    (4, "вещественное число (со знаком и без, с дробной частью и без, "
        "с целой частью и без)",
     r"(?<![\w.,])[-+]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?!\w|[.,][0-9])"),
    (5, "натуральные числа (возможно, окружённые буквами)",
     r"(?<![0-9])[1-9][0-9]*"),
    (6, "слова из заглавных букв (возможно внутри слов, не короче двух)",
     r"[A-ZА-ЯЁ]{2,}"),
    (7, "слова, в которых есть русская буква, а после неё цифра",
     r"\b\w*[а-яёА-ЯЁ]\w*[0-9]\w*\b"),
    (8, "слова, начинающиеся с заглавной русской или латинской буквы",
     r"\b[A-ZА-ЯЁ]\w*"),
    (9, "слова, начинающиеся с гласной",
     r"\b[аеёиоуыэюяaeiou]\w*"),
]

CHECKS = [
    (1, "23.10.2026", True), (1, "23.10.26", True), (1, "31.12.99", True),
    (1, "32.01.2026", False), (1, "23.13.2026", False), (1, "1.1.2026", False),
    (1, "23.10.202", False), (1, "23-10-2026", False),
    (2, "14:58", True), (2, "14.58", True), (2, "9:05", True),
    (2, "00.00", True), (2, "23:59", True), (2, "24:00", False),
    (2, "12:60", False), (2, "7:5", False),
    (3, "42", True), (3, "-7", True), (3, "+15", True), (3, "007", True),
    (3, "3.14", False), (3, "--1", False), (3, "+", False), (3, "12a", False),
    (4, "3.14", True), (4, "-0.5", True), (4, "+.5", True), (4, ".5", True),
    (4, "42", True), (4, "-7", True), (4, "1.", False), (4, ".", False),
    (4, "1e5", False), (4, "1.2.3", False),
]

SAMPLE = ("Сегодня 23.10.2026, лабораторная в 14:58 или 14.58. Цена -15 руб., "
          "курс +3.75 и .5 или 42, а также abc123def45. Телефон 123-12-12. "
          "ПРИВЕТ, мир: аааБББввв! Москва, Apple, iPhone, Урок9 и урок2, "
          "Ёж, ива, Олег, Hello world, ok.")


def show_matches(text):
    for number, title, pattern in TASKS:
        found = [m.group(0) for m in re.finditer(pattern, text, re.IGNORECASE
                 if number == 9 else 0)]
        print("{0}) {1}: {2}".format(number, title, found))


if __name__ == "__main__":
    print("Проверка пунктов 1-4 (полное совпадение):")
    errors = 0
    patterns = {number: pattern for number, title, pattern in TASKS}
    for number, string, expected in CHECKS:
        result = re.fullmatch(patterns[number], string) is not None
        mark = "ok" if result == expected else "ОШИБКА"
        if result != expected:
            errors += 1
        print("  пункт {0}: {1:<12} -> {2!s:<5} {3}"
              .format(number, string, result, mark))
    print("Ошибок: {0} из {1}".format(errors, len(CHECKS)))
    print()
    print("Поиск в тексте:")
    print(SAMPLE)
    show_matches(SAMPLE)
    print()
    while True:
        try:
            line = input("Введите свою строку (пустая строка - выход): ")
        except EOFError:
            break
        if line == "":
            break
        show_matches(line)
