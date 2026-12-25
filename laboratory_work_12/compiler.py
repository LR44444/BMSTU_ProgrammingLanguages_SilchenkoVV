from dataclasses import dataclass, field

from functions import Node

BINARY = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV", "%": "MOD",
          "==": "EQ", "!=": "NE", "<": "LT", ">": "GT", "<=": "LE", ">=": "GE"}
DEFAULTS = {"целое": 0, "цел": 0, "вещ": 0.0, "вещественное": 0.0, "строка": ""}


class CompileError(Exception):
    pass


@dataclass
class Instruction:
    op: str
    arg: object = None


@dataclass
class Code:
    name: str
    params: int = 0
    instructions: list = field(default_factory=list)
    names: dict = field(default_factory=dict)


def assigned_names(statements):
    for node in statements:
        if node.kind in ("Объявл", "Присв"):
            yield node.name
        for value in vars(node).values():
            if isinstance(value, list):
                yield from assigned_names([v for v in value if isinstance(v, Node)])


class Compiler:
    def __init__(self):
        self.consts = []
        self.functions = {}
        self.main = Code("<программа>")
        self.code = self.main

    def emit(self, op, arg=None):
        self.code.instructions.append(Instruction(op, arg))
        return len(self.code.instructions) - 1

    def patch(self, index):
        self.code.instructions[index].arg = len(self.code.instructions)

    def const(self, value):
        for index, item in enumerate(self.consts):
            if type(item) is type(value) and item == value:
                return index
        self.consts.append(value)
        return len(self.consts) - 1

    def slot(self, name):
        return self.code.names.setdefault(name, len(self.code.names))

    def load(self, name):
        if self.code is not self.main and name not in self.code.names:
            self.emit("LOAD_GLOBAL", self.main.names.setdefault(name, len(self.main.names)))
        else:
            self.emit("LOAD_VAR", self.slot(name))

    def compile(self, program):
        for node in program.functions:
            if node.name in self.functions:
                raise CompileError(f"функция {node.name} объявлена повторно")
            if len(set(node.params)) != len(node.params):
                raise CompileError(f"повтор имени параметра в функции {node.name}")
            self.functions[node.name] = Code(node.name, len(node.params))
        for node in program.functions:
            self.code = self.functions[node.name]
            for name in [*node.params, *assigned_names(node.body)]:
                self.slot(name)
            self.block(node.body)
            self.emit("LOAD_CONST", self.const(0))
            self.emit("RET")
        self.code = self.main
        self.block(program.body)
        self.emit("HALT")
        return self

    def block(self, statements):
        for node in statements:
            self.statement(node)

    def statement(self, node):
        match node.kind:
            case "Объявл":
                if node.init is None:
                    self.emit("LOAD_CONST", self.const(DEFAULTS[node.typ]))
                else:
                    self.expression(node.init)
                self.emit("STORE_VAR", self.slot(node.name))
            case "Присв":
                if node.op != "=":
                    self.load(node.name)
                self.expression(node.expr)
                if node.op != "=":
                    self.emit(BINARY[node.op[0]])
                self.emit("STORE_VAR", self.slot(node.name))
            case "Печать":
                for arg in node.args:
                    self.expression(arg)
                self.emit("PRINT", len(node.args))
            case "Если":
                self.expression(node.cond)
                to_else = self.emit("JUMP_IF_FALSE")
                self.block(node.then)
                to_end = self.emit("JUMP_FWD")
                self.patch(to_else)
                self.block(node.els or [])
                self.patch(to_end)
            case "Пока":
                start = len(self.code.instructions)
                self.expression(node.cond)
                to_exit = self.emit("JUMP_IF_FALSE")
                self.block(node.body)
                self.emit("LOOP", start)
                self.patch(to_exit)
            case "Блок":
                self.block(node.body)
            case "Возврат":
                if node.expr is None:
                    self.emit("LOAD_CONST", self.const(0))
                else:
                    self.expression(node.expr)
                if self.code is self.main:
                    self.emit("POP")
                    self.emit("HALT")
                else:
                    self.emit("RET")
            case "ВызовОпер":
                self.expression(node.call)
                self.emit("POP")
            case _:
                raise CompileError(f"неизвестный оператор {node.kind}")

    def expression(self, node):
        match node.kind:
            case "Число" | "Строка":
                self.emit("LOAD_CONST", self.const(node.value))
            case "Имя":
                self.load(node.name)
            case "УнОп":
                self.expression(node.operand)
                if node.op != "+":
                    self.emit("UMINUS" if node.op == "-" else "NOT")
            case "БинОп" if node.op in ("&&", "||"):
                self.logical(node)
            case "БинОп":
                self.expression(node.l)
                self.expression(node.r)
                self.emit(BINARY[node.op])
            case "Вызов":
                function = self.functions.get(node.name)
                if function is None:
                    raise CompileError(f"неизвестная функция {node.name}")
                if len(node.args) != function.params:
                    raise CompileError(f"функция {node.name}: нужно аргументов {function.params}, "
                                       f"передано {len(node.args)}")
                for arg in node.args:
                    self.expression(arg)
                self.emit("CALL", node.name)
            case _:
                raise CompileError(f"неизвестный узел {node.kind}")

    def logical(self, node):
        self.expression(node.l)
        if node.op == "||":
            self.emit("NOT")
        short = self.emit("JUMP_IF_FALSE")
        self.expression(node.r)
        self.emit("NOT")
        self.emit("NOT")
        end = self.emit("JUMP_FWD")
        self.patch(short)
        self.emit("LOAD_CONST", self.const(node.op == "||"))
        self.patch(end)
