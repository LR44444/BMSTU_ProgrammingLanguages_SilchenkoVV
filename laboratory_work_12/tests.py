import random
import unittest

from functions import parse
from compiler import Compiler, CompileError
from interp import Interpreter
from vm import run

FACT = "функция ф(n) { если n < 2 { возврат 1; } возврат n * ф(n - 1); } "


def build(body):
    return Compiler().compile(parse("программа Т { " + body + " } конец"))


def vm_output(body):
    result = []
    run(build(body), result.append)
    return result


def tree_output(body):
    result = []
    Interpreter(parse("программа Т { " + body + " } конец"), result.append).run()
    return result


def random_expression(depth):
    if depth == 0:
        return random.choice(["a", "b", str(random.randint(1, 9))])
    op = random.choice(["+", "-", "*"])
    return f"({random_expression(depth - 1)} {op} {random_expression(depth - 1)})"


class VMTests(unittest.TestCase):
    def test_reference_listing(self):
        code = build("x = 3; печать(x * x + 1);").main.instructions
        self.assertEqual([i.op for i in code],
                         ["LOAD_CONST", "STORE_VAR", "LOAD_VAR", "LOAD_VAR", "MUL",
                          "LOAD_CONST", "ADD", "PRINT", "HALT"])

    def test_operand_order(self):
        self.assertEqual(vm_output("печать(10 - 3, 8 / 2);"), ["7 4.0"])

    def test_patches(self):
        body = ("i = 0; s = 0; пока i < 3 { j = 0; пока j < 3 { если j == 1 { s += 10; } "
                "иначе { s += 1; } j += 1; } i += 1; } печать(s);")
        self.assertEqual(vm_output(body), ["36"])

    def test_factorial(self):
        for n, expected in [(0, 1), (1, 1), (5, 120), (10, 3628800)]:
            self.assertEqual(vm_output(FACT + f"печать(ф({n}));"), [str(expected)])

    def test_large_factorial(self):
        self.assertEqual(vm_output(FACT + "печать(ф(25));"), ["15511210043330985984000000"])

    def test_recursion_limit(self):
        with self.assertRaisesRegex(RuntimeError, "глубина"):
            vm_output(FACT + "печать(ф(5000));")

    def test_errors(self):
        for body, text in [("печать(1 / 0);", "ноль"), ("печать(z);", "не определена")]:
            with self.assertRaisesRegex(RuntimeError, text):
                vm_output(body)

    def test_compile_errors(self):
        for body in ["печать(г(1));", FACT + "печать(ф(1, 2));"]:
            with self.assertRaises(CompileError):
                build(body)

    def test_short_circuit(self):
        self.assertEqual(vm_output("печать(ложь && 1 / 0 > 0, истина || 1 / 0 > 0);"),
                         ["ложь истина"])

    def test_random_programs(self):
        random.seed(19)
        for _ in range(50):
            body = (f"a = {random.randint(-9, 9)}; b = {random.randint(-9, 9)}; "
                    f"x = {random_expression(3)}; если x > 0 {{ печать(x); }} "
                    f"иначе {{ печать(-x, a < b); }}")
            self.assertEqual(vm_output(body), tree_output(body), body)


if __name__ == "__main__":
    unittest.main()
