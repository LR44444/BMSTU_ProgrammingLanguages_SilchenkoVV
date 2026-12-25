import os
import sys

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "laboratory_work_10"))

from tokens import KW, ID, INT, FLOAT, STR, OP, SEP, EOF
from ast_nodes import (Программа, Объявл, Присв, Если, Пока, Печать, Возврат,
                       Блок, БинОп, УнОп, Число, Строка, Имя)

TYPES = {"целое", "цел", "вещ", "вещественное", "строка"}
RESERVED = TYPES | {"печать", "конец"}


class ParseError(Exception):
    def __init__(self, msg, token):
        super().__init__(msg)
        self.msg, self.token = msg, token

    def where(self):
        return f"[{self.token.line}:{self.token.col}]"

    def __str__(self):
        return f"ParseError {self.where()}: {self.msg}"


class Parser:
    LEVELS = [("||",), ("&&",), ("==", "!=", "<", ">", "<=", ">="), ("+", "-"), ("*", "/", "%")]

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self, offset=0):
        return self.tokens[min(self.pos + offset, len(self.tokens) - 1)]

    def next(self):
        token = self.peek()
        if token.kind != EOF:
            self.pos += 1
        return token

    def check(self, value, offset=0):
        token = self.peek(offset)
        return token.kind not in (STR, EOF) and token.value == value

    def match(self, value):
        return self.next() if self.check(value) else None

    def expect(self, value):
        if not self.check(value):
            raise ParseError(f"ожидалось {value}, получено {self.peek().value!r}", self.peek())
        return self.next()

    def expect_name(self):
        token = self.peek()
        if token.kind != ID or token.value in RESERVED:
            raise ParseError(f"ожидалось имя, получено {token.value!r}", token)
        return self.next().value

    def parse_program(self):
        self.expect("программа")
        name = self.expect_name()
        body = self.parse_body()
        self.expect("конец")
        if self.peek().kind != EOF:
            raise ParseError("лишний текст после 'конец'", self.peek())
        return Программа(name=name, body=body)

    def parse_body(self):
        self.expect("{")
        body = []
        while not self.check("}") and self.peek().kind != EOF:
            body.append(self.parse_statement())
        self.expect("}")
        return body

    def parse_statement(self):
        if self.check("если"):
            return self.parse_if()
        if self.check("пока"):
            self.next()
            cond = self.parse_expression()
            return Пока(cond=cond, body=self.parse_body())
        if self.check("печать"):
            return self.parse_print()
        if self.check("возврат"):
            return self.parse_return()
        if self.check("{"):
            return Блок(body=self.parse_body())
        if self.peek().kind == ID:
            return self.parse_decl() if self.check(":", 1) else self.parse_assign()
        raise ParseError(f"неожиданный токен {self.peek().value!r}", self.peek())

    def parse_decl(self):
        name = self.expect_name()
        self.expect(":")
        if self.peek().value not in TYPES:
            raise ParseError("ожидался тип", self.peek())
        typ = self.next().value
        init = self.parse_expression() if self.match("=") else None
        self.expect(";")
        return Объявл(name=name, typ=typ, init=init)

    def parse_assign(self):
        name = self.expect_name()
        if self.peek().value not in ("=", "+=", "-="):
            raise ParseError(f"ожидался оператор присваивания, получено {self.peek().value!r}",
                             self.peek())
        op = self.next().value
        expr = self.parse_expression()
        self.expect(";")
        return Присв(name=name, op=op, expr=expr)

    def parse_if(self):
        self.next()
        cond = self.parse_expression()
        then = self.parse_body()
        other = self.parse_body() if self.match("иначе") else None
        return Если(cond=cond, then=then, els=other)

    def parse_print(self):
        self.next()
        args = []
        if self.match("("):
            args = self.parse_list()
            self.expect(")")
        self.expect(";")
        return Печать(args=args)

    def parse_list(self):
        items = [self.parse_expression()]
        while self.match(","):
            items.append(self.parse_expression())
        return items

    def parse_return(self):
        self.next()
        expr = None if self.check(";") else self.parse_expression()
        self.expect(";")
        return Возврат(expr=expr)

    def parse_expression(self, level=0):
        if level == len(self.LEVELS):
            return self.parse_unary()
        node = self.parse_expression(level + 1)
        while self.peek().kind == OP and self.peek().value in self.LEVELS[level]:
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_expression(level + 1))
        return node

    def parse_unary(self):
        if self.peek().kind == OP and self.peek().value in ("!", "-", "+"):
            op = self.next().value
            return УнОп(op=op, operand=self.parse_unary())
        return self.parse_primary()

    def parse_primary(self):
        token = self.peek()
        if token.kind == INT:
            self.next()
            return Число(value=int(token.value, 0))
        if token.kind == FLOAT:
            self.next()
            return Число(value=float(token.value))
        if token.kind == STR:
            self.next()
            return Строка(value=token.value)
        if token.kind == KW and token.value in ("истина", "ложь"):
            self.next()
            return Число(value=token.value == "истина")
        if token.kind == ID:
            return Имя(name=self.expect_name())
        if self.match("("):
            node = self.parse_expression()
            self.expect(")")
            return node
        raise ParseError(f"неожиданный токен {token.value!r}", token)
