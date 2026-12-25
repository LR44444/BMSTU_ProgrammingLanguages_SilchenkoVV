import os
import sys

for folder in ("laboratory_work_10", "laboratory_work_11"):
    sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", folder))

from parser import Parser, ParseError
from lexer import tokenize
from tokens import ID
from ast_nodes import Node, Программа


class Функция(Node): pass
class Вызов(Node): pass
class ВызовОпер(Node): pass


class FunctionParser(Parser):
    def parse_statement(self):
        if self.check("функция"):
            raise ParseError("функции объявляются только на верхнем уровне", self.peek())
        if self.peek().kind == ID and self.peek().value != "печать" and self.check("(", 1):
            call = self.parse_primary()
            self.expect(";")
            return ВызовОпер(call=call)
        return super().parse_statement()

    def parse_function(self):
        self.expect("функция")
        name = self.expect_name()
        self.expect("(")
        params = []
        if not self.check(")"):
            params.append(self.expect_name())
            while self.match(","):
                params.append(self.expect_name())
        self.expect(")")
        return Функция(name=name, params=params, body=self.parse_body())

    def parse_primary(self):
        if self.peek().kind == ID and self.check("(", 1):
            name = self.expect_name()
            self.expect("(")
            args = [] if self.check(")") else self.parse_list()
            self.expect(")")
            return Вызов(name=name, args=args)
        return super().parse_primary()

    def parse_program(self):
        self.expect("программа")
        name = self.expect_name()
        self.expect("{")
        functions, body = [], []
        while not self.check("}") and self.peek().value != "":
            if self.check("функция"):
                functions.append(self.parse_function())
            else:
                body.append(self.parse_statement())
        self.expect("}")
        self.expect("конец")
        if self.peek().value != "":
            raise ParseError("лишний текст после 'конец'", self.peek())
        return Программа(name=name, functions=functions, body=body)


def parse(source):
    return FunctionParser(tokenize(source)).parse_program()
