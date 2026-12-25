class Node:
    def __init__(self, **attrs):
        self.__dict__.update(attrs)

    @property
    def kind(self):
        return type(self).__name__


class Программа(Node): pass
class Объявл(Node): pass
class Присв(Node): pass
class Если(Node): pass
class Пока(Node): pass
class Печать(Node): pass
class Возврат(Node): pass
class Блок(Node): pass
class БинОп(Node): pass
class УнОп(Node): pass
class Число(Node): pass
class Строка(Node): pass
class Имя(Node): pass
