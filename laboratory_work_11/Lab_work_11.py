import os
import sys

from parser import Parser, ParseError
from lexer import tokenize
from tokens import LexError
from ast_nodes import Node


def label(node):
    parts = {
        "Программа": lambda: node.name,
        "Объявл": lambda: f"{node.name} : {node.typ}",
        "Присв": lambda: f"{node.name} {node.op}",
        "БинОп": lambda: node.op,
        "УнОп": lambda: node.op,
        "Число": lambda: node.value,
        "Строка": lambda: repr(node.value),
        "Имя": lambda: node.name,
    }
    return f"{node.kind}[{parts[node.kind]()}]" if node.kind in parts else node.kind


def dump(node, indent=0):
    lines = ["   " * indent + label(node)]
    for key, value in vars(node).items():
        if isinstance(value, Node):
            lines += dump(value, indent + 1)
        elif isinstance(value, list):
            if key == "els":
                lines.append("   " * indent + "иначе")
            for child in value:
                if isinstance(child, Node):
                    lines += dump(child, indent + 1)
    return lines


def main():
    default = os.path.join(os.path.dirname(os.path.abspath(__file__)), "example.src")
    path = sys.argv[1] if len(sys.argv) > 1 else default
    try:
        with open(path, encoding="utf-8") as file:
            source = file.read()
        tree = Parser(tokenize(source)).parse_program()
    except (OSError, LexError, ParseError) as error:
        print(error)
        return 1
    print("разбор завершён без ошибок")
    print("\n".join(dump(tree)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
