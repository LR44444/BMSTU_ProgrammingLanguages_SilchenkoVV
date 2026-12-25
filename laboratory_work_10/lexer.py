from tokens import (KW, ID, INT, FLOAT, STR, OP, SEP, EOF, KEYWORDS, LETTERS, DIGITS,
                    HEX_DIGITS, BIN_DIGITS, DOUBLE_OPS, SINGLE_OPS, SEPARATORS,
                    ESCAPES, Token, LexError)


def is_ident_start(ch):
    return ch in LETTERS


def is_ident_char(ch):
    return ch in LETTERS or ch in DIGITS


class Lexer:
    def __init__(self, source):
        self.src = source
        self.pos = 0
        self.line = 1
        self.col = 1

    def peek(self, offset=0):
        i = self.pos + offset
        return self.src[i] if i < len(self.src) else ""

    def advance(self):
        ch = self.src[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return ch

    def tokenize(self):
        tokens, errors = self.scan()
        if errors:
            raise errors[0]
        return tokens

    def scan(self):
        tokens, errors = [], []
        while self.pos < len(self.src):
            try:
                token = self.next_token()
                if token:
                    tokens.append(token)
            except LexError as error:
                errors.append(error)
        tokens.append(Token(EOF, "", self.line, self.col))
        return tokens, errors

    def next_token(self):
        ch = self.peek()
        if ch.isspace():
            self.advance()
        elif ch == "#" or (ch == "/" and self.peek(1) == "/"):
            self.skip_line_comment()
        elif ch == "/" and self.peek(1) == "*":
            self.skip_block_comment()
        elif ch in DIGITS:
            return self.read_number()
        elif is_ident_start(ch):
            return self.read_identifier()
        elif ch == '"':
            return self.read_string()
        elif ch + self.peek(1) in DOUBLE_OPS or ch in SINGLE_OPS or ch in SEPARATORS:
            return self.read_operator()
        else:
            line, col = self.line, self.col
            self.advance()
            raise LexError(f"недопустимый символ {ch!r}", line, col)
        return None

    def skip_line_comment(self):
        while self.peek() not in ("", "\n"):
            self.advance()

    def skip_block_comment(self):
        line, col = self.line, self.col
        self.advance()
        self.advance()
        while self.peek():
            if self.peek() == "*" and self.peek(1) == "/":
                self.advance()
                self.advance()
                return
            self.advance()
        raise LexError("незакрытый блочный комментарий", line, col)

    def read_digits(self, allowed):
        count = 0
        while self.peek() in allowed:
            self.advance()
            count += 1
        return count

    def read_number(self):
        line, col, start = self.line, self.col, self.pos
        kind = INT
        if self.peek() == "0" and self.peek(1) in ("x", "X", "b", "B"):
            prefix = self.advance() + self.advance()
            allowed = HEX_DIGITS if prefix[1] in "xX" else BIN_DIGITS
            if not self.read_digits(allowed):
                raise LexError(f"ожидаются цифры после {prefix}", line, col)
        else:
            self.read_digits(DIGITS)
            if self.peek() == ".":
                self.advance()
                if not self.read_digits(DIGITS):
                    raise LexError("ожидаются цифры после точки", line, col)
                kind = FLOAT
            if self.peek() in ("e", "E"):
                self.advance()
                if self.peek() in ("+", "-"):
                    self.advance()
                if not self.read_digits(DIGITS):
                    raise LexError("ожидаются цифры в экспоненте", line, col)
                kind = FLOAT
        text = self.src[start:self.pos]
        if kind == INT and len(text) > 1 and text[0] == "0" and text[1] in DIGITS:
            raise LexError(f"ведущий ноль в числе {text}", line, col)
        return Token(kind, text, line, col)

    def read_identifier(self):
        line, col, start = self.line, self.col, self.pos
        while is_ident_char(self.peek()):
            self.advance()
        text = self.src[start:self.pos]
        return Token(KW if text in KEYWORDS else ID, text, line, col)

    def read_string(self):
        line, col = self.line, self.col
        self.advance()
        parts, error = [], None
        while self.peek() not in ("", "\n"):
            if self.peek() == '"':
                self.advance()
                if error:
                    raise error
                return Token(STR, "".join(parts), line, col)
            if self.peek() == "\\":
                esc_line, esc_col = self.line, self.col
                self.advance()
                esc = self.peek()
                if esc in ("", "\n"):
                    break
                self.advance()
                if esc in ESCAPES:
                    parts.append(ESCAPES[esc])
                else:
                    error = error or LexError(
                        f"неизвестная escape-последовательность \\{esc}", esc_line, esc_col)
            else:
                parts.append(self.advance())
        if self.peek() == "\n":
            raise LexError("перевод строки внутри литерала", self.line, self.col)
        raise LexError("незакрытый строковый литерал", line, col)

    def read_operator(self):
        line, col = self.line, self.col
        pair = self.peek() + self.peek(1)
        if pair in DOUBLE_OPS:
            self.advance()
            self.advance()
            return Token(OP, pair, line, col)
        one = self.advance()
        return Token(SEP if one in SEPARATORS else OP, one, line, col)


def tokenize(source):
    return Lexer(source).tokenize()
