from dataclasses import dataclass

KW, ID, INT, FLOAT, STR, OP, SEP, EOF = "KW", "ID", "INT", "FLOAT", "STR", "OP", "SEP", "EOF"

KEYWORDS = {"если", "иначе", "пока", "возврат", "функция", "истина", "ложь", "программа"}

LETTERS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
              "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя_")
DIGITS = set("0123456789")
HEX_DIGITS = DIGITS | set("abcdefABCDEF")
BIN_DIGITS = set("01")

DOUBLE_OPS = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++"}
SINGLE_OPS = set("+-*/%=<>!")
SEPARATORS = set("(){}[],;.:")
ESCAPES = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}


@dataclass
class Token:
    kind: str
    value: str
    line: int
    col: int


class LexError(Exception):
    def __init__(self, msg, line, col):
        super().__init__(msg)
        self.msg, self.line, self.col = msg, line, col

    def where(self):
        return f"[{self.line}:{self.col}]"

    def __str__(self):
        return f"LexError {self.where()}: {self.msg}"
