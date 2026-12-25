import operator

OPERATIONS = {"ADD": operator.add, "SUB": operator.sub, "MUL": operator.mul,
              "DIV": operator.truediv, "MOD": operator.mod, "EQ": operator.eq,
              "NE": operator.ne, "LT": operator.lt, "GT": operator.gt,
              "LE": operator.le, "GE": operator.ge}
UNSET = object()
MAX_DEPTH = 1000


def show(value):
    if isinstance(value, bool):
        return "истина" if value else "ложь"
    return str(value)


def apply(function, left, right):
    try:
        return function(left, right)
    except ZeroDivisionError:
        raise RuntimeError("деление на ноль") from None
    except TypeError:
        raise RuntimeError("несовместимые типы операндов") from None


def run(program, output=print):
    stack, frames = [], []
    code = program.main
    global_vars = local_vars = [UNSET] * len(code.names)
    ip = 0

    def read(variables, index, names):
        if variables[index] is UNSET:
            raise RuntimeError(f"переменная {list(names)[index]} не определена")
        return variables[index]

    while True:
        instruction = code.instructions[ip]
        ip += 1
        op, arg = instruction.op, instruction.arg
        if op == "LOAD_CONST":
            stack.append(program.consts[arg])
        elif op == "LOAD_VAR":
            stack.append(read(local_vars, arg, code.names))
        elif op == "LOAD_GLOBAL":
            stack.append(read(global_vars, arg, program.main.names))
        elif op == "STORE_VAR":
            local_vars[arg] = stack.pop()
        elif op in OPERATIONS:
            right = stack.pop()
            left = stack.pop()
            stack.append(apply(OPERATIONS[op], left, right))
        elif op == "UMINUS":
            stack.append(-stack.pop())
        elif op == "NOT":
            stack.append(not stack.pop())
        elif op == "JUMP_IF_FALSE":
            if not stack.pop():
                ip = arg
        elif op in ("JUMP_FWD", "LOOP"):
            ip = arg
        elif op == "PRINT":
            values = [stack.pop() for _ in range(arg)]
            output(" ".join(show(v) for v in reversed(values)))
        elif op == "POP":
            stack.pop()
        elif op == "CALL":
            if len(frames) >= MAX_DEPTH:
                raise RuntimeError("превышена глубина рекурсии")
            function = program.functions[arg]
            frames.append((code, ip, local_vars))
            local_vars = [UNSET] * len(function.names)
            for index in range(function.params - 1, -1, -1):
                local_vars[index] = stack.pop()
            code, ip = function, 0
        elif op == "RET":
            code, ip, local_vars = frames.pop()
        elif op == "HALT":
            break
        else:
            raise RuntimeError(f"неизвестная инструкция {op}")
    if stack:
        raise RuntimeError("нарушен инвариант: стек не пуст после HALT")
