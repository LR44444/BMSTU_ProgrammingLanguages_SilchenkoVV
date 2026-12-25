import sys

from functions import parse, ParseError
from tokens import LexError
from compiler import Compiler, CompileError
from disasm import disasm
from vm import run

SAMPLE = """программа Факториал {
    функция факториал(n) {
        если n < 2 {
            возврат 1;
        }
        возврат n * факториал(n - 1);
    }
    печать(факториал(5));
} конец
"""


def execute(source, listing=True):
    try:
        program = Compiler().compile(parse(source))
        if listing:
            print(disasm(program))
        run(program)
    except (LexError, ParseError, CompileError, RuntimeError) as error:
        print(f"Ошибка: {error}")


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as file:
            execute(file.read())
        return
    execute(SAMPLE)
    while True:
        try:
            line = input(">>> ")
        except EOFError:
            break
        if not line:
            break
        execute(f"программа Р {{ {line} }} конец")


if __name__ == "__main__":
    main()
