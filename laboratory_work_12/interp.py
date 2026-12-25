import sys

from compiler import BINARY, DEFAULTS
from vm import OPERATIONS, apply, show

sys.setrecursionlimit(30000)


class Return(Exception):
    def __init__(self, value):
        self.value = value


class Interpreter:
    def __init__(self, program, output=print):
        self.program = program
        self.output = output
        self.functions = {f.name: f for f in program.functions}
        self.globals = {}

    def run(self):
        try:
            self.block(self.program.body, self.globals)
        except Return:
            pass

    def block(self, statements, scope):
        for node in statements:
            self.statement(node, scope)

    def statement(self, node, scope):
        match node.kind:
            case "Объявл":
                scope[node.name] = (DEFAULTS[node.typ] if node.init is None
                                    else self.evaluate(node.init, scope))
            case "Присв":
                if node.op == "=":
                    scope[node.name] = self.evaluate(node.expr, scope)
                else:
                    if node.name not in scope:
                        raise RuntimeError(f"переменная {node.name} не определена")
                    old = scope[node.name]
                    scope[node.name] = apply(OPERATIONS[BINARY[node.op[0]]], old,
                                             self.evaluate(node.expr, scope))
            case "Печать":
                values = [self.evaluate(a, scope) for a in node.args]
                self.output(" ".join(show(v) for v in values))
            case "Если":
                branch = node.then if self.evaluate(node.cond, scope) else node.els or []
                self.block(branch, scope)
            case "Пока":
                while self.evaluate(node.cond, scope):
                    self.block(node.body, scope)
            case "Блок":
                self.block(node.body, scope)
            case "Возврат":
                raise Return(0 if node.expr is None else self.evaluate(node.expr, scope))
            case "ВызовОпер":
                self.evaluate(node.call, scope)

    def evaluate(self, node, scope):
        match node.kind:
            case "Число" | "Строка":
                return node.value
            case "Имя":
                if node.name in scope:
                    return scope[node.name]
                if node.name in self.globals:
                    return self.globals[node.name]
                raise RuntimeError(f"переменная {node.name} не определена")
            case "УнОп":
                value = self.evaluate(node.operand, scope)
                return -value if node.op == "-" else not value if node.op == "!" else value
            case "БинОп":
                left = self.evaluate(node.l, scope)
                if node.op == "&&":
                    return bool(left) and bool(self.evaluate(node.r, scope))
                if node.op == "||":
                    return bool(left) or bool(self.evaluate(node.r, scope))
                return apply(OPERATIONS[BINARY[node.op]], left, self.evaluate(node.r, scope))
            case "Вызов":
                function = self.functions[node.name]
                values = [self.evaluate(a, scope) for a in node.args]
                try:
                    self.block(function.body, dict(zip(function.params, values)))
                except Return as result:
                    return result.value
                return 0
