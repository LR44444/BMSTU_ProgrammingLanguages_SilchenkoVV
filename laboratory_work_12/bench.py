import timeit

from functions import parse
from compiler import Compiler
from interp import Interpreter
from vm import run

SOURCE = """программа Замер {
    функция факториал(n) {
        если n < 2 { возврат 1; }
        возврат n * факториал(n - 1);
    }
    i = 0;
    пока i < 2000 {
        r = факториал(20);
        i += 1;
    }
    печать(r);
} конец
"""


def factorial(n):
    if n < 2:
        return 1
    return n * factorial(n - 1)


def python_run():
    i = 0
    while i < 2000:
        r = factorial(20)
        i += 1
    return r


def main():
    tree = parse(SOURCE)
    program = Compiler().compile(tree)
    silent = lambda text: None
    runners = {"CPython": python_run,
               "Интерпретатор дерева": Interpreter(tree, silent).run,
               "Стековая ВМ": lambda: run(program, silent)}
    for name, runner in runners.items():
        times = timeit.repeat(runner, number=1, repeat=5)
        print(f"{name:<22}{sum(times) / len(times) * 1000:10.2f} мс")


if __name__ == "__main__":
    main()
