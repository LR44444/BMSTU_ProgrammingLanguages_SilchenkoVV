import sys

from lexer import Lexer

POSITIVE = [
    ("счётчик_1 : целое = 0;", "ID SEP ID OP INT SEP"),
    ("Температура = 36.6;", "ID OP FLOAT SEP"),
    ("Если = 1;", "ID OP INT SEP"),
    ("если x { }", "KW ID SEP SEP"),
    ("0x1F 0b1010 0", "INT INT INT"),
    ("1e-5 2.5E+3", "FLOAT FLOAT"),
    ("a<=b==c", "ID OP ID OP ID"),
    ("i++ s+=1", "ID OP ID OP INT"),
    ('"а\\tб"', "STR"),
    ("x // итог\n/* блок\n */ y", "ID ID"),
    ("счёт-чик", "ID OP ID"),
    ("2путь", "INT ID"),
]

NEGATIVE = [
    ("x = @;", "[1:5]"),
    ('s = "abc', "[1:5]"),
    ('"ab\ncd', "[1:4]"),
    ("/* нет конца", "[1:1]"),
    ("0x;", "[1:1]"),
    ("1e+;", "[1:1]"),
    ("x = 3.;", "[1:5]"),
    ('"а\\qб"', "[1:3]"),
    ("π = 3", "[1:1]"),
]


def main():
    passed = 0
    for source, expected in POSITIVE:
        tokens, errors = Lexer(source).scan()
        actual = " ".join(t.kind for t in tokens[:-1])
        ok = not errors and actual == expected
        passed += ok
        print("PASS" if ok else "FAIL", repr(source), "->", actual)
    for source, where in NEGATIVE:
        _, errors = Lexer(source).scan()
        ok = bool(errors) and errors[0].where() == where
        passed += ok
        print("PASS" if ok else "FAIL", repr(source), "->", errors[0] if errors else "нет ошибки")
    total = len(POSITIVE) + len(NEGATIVE)
    print(f"Итог: {passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
