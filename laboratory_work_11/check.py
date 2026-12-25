import sys

from parser import Parser, ParseError
from lexer import tokenize
from tokens import LexError
from Lab_work_11 import dump


def run(body):
    try:
        tree = Parser(tokenize("программа Т { " + body + " } конец")).parse_program()
    except (LexError, ParseError) as error:
        return str(error)
    return " ".join(line.strip() for line in dump(tree)[1:])


CASES = [
    ("x : целое;", "Объявл[x : целое]"),
    ('y : строка = "т";', "Объявл[y : строка] Строка['т']"),
    ("a = 0x1F;", "Присв[a =] Число[31]"),
    ("a = 0b1010;", "Присв[a =] Число[10]"),
    ("a = 1e-5;", "Присв[a =] Число[1e-05]"),
    ("s = 2 + x * 3;", "Присв[s =] БинОп[+] Число[2] БинОп[*] Имя[x] Число[3]"),
    ("s = 1 - 2 - 3;", "Присв[s =] БинОп[-] БинОп[-] Число[1] Число[2] Число[3]"),
    ("s = (2 + 3) * 4;", "Присв[s =] БинОп[*] БинОп[+] Число[2] Число[3] Число[4]"),
    ("s = -x + !y;", "Присв[s =] БинОп[+] УнОп[-] Имя[x] УнОп[!] Имя[y]"),
    ("s = a && b || c;", "Присв[s =] БинОп[||] БинОп[&&] Имя[a] Имя[b] Имя[c]"),
    ("если x < 1 { печать; } иначе { возврат; }",
     "Если БинОп[<] Имя[x] Число[1] Печать иначе Возврат"),
    ("пока i < 5 { i += 1; }", "Пока БинОп[<] Имя[i] Число[5] Присв[i +=] Число[1]"),
    ("печать(x, 2);", "Печать Имя[x] Число[2]"),
    ("{ возврат x; }", "Блок Возврат Имя[x]"),
    ("x = $;", "LexError [1:19]: недопустимый символ '$'"),
    ('s = "абв;', "LexError [1:19]: незакрытый строковый литерал"),
    ('s = "а\\qб";', "LexError [1:21]: неизвестная escape-последовательность \\q"),
    ("x = 2", "ParseError [1:21]: ожидалось ;, получено '}'"),
]


def main():
    passed = 0
    for number, (body, expected) in enumerate(CASES, 1):
        actual = run(body)
        ok = actual == expected
        passed += ok
        print(f"[{number:02}] {'PASS' if ok else 'FAIL'} {body} -> {actual}")
    print(f"Итог: {passed}/{len(CASES)}")
    return 0 if passed == len(CASES) else 1


if __name__ == "__main__":
    sys.exit(main())
