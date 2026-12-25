import sys

from lexer import Lexer

SAMPLE = """программа
    счётчик_1 : целое = 0;
    пока (счётчик_1 < 10) {
        если (счётчик_1 % 2 == 0) {
            печать("чётное\\n");
        } иначе {
            счётчик_1 += 1;
        }
    }
конец
"""


def format_table(tokens):
    rows = [f"{'№':>3}  {'Тип':<6}{'Лексема':<16}{'Строка':>6}{'Столбец':>9}"]
    for number, token in enumerate(tokens, 1):
        value = repr(token.value) if token.kind == "STR" else token.value
        rows.append(f"{number:>3}  {token.kind:<6}{value:<16}{token.line:>6}{token.col:>9}")
    return "\n".join(rows)


def main():
    source = SAMPLE
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as file:
            source = file.read()
    tokens, errors = Lexer(source).scan()
    print(format_table(tokens))
    for error in errors:
        print(error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
