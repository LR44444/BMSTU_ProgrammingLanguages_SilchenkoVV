def disasm(program):
    lines = []
    for code in [*program.functions.values(), program.main]:
        lines.append(f"== {code.name} ==")
        names = list(code.names)
        for index, instruction in enumerate(code.instructions):
            op, arg = instruction.op, instruction.arg
            note = ""
            if op == "LOAD_CONST":
                note = repr(program.consts[arg])
            elif op in ("LOAD_VAR", "STORE_VAR"):
                note = names[arg]
            elif op == "LOAD_GLOBAL":
                note = list(program.main.names)[arg]
            text = f"{index:3}  {op:<14}{'' if arg is None else arg}"
            lines.append(f"{text:<28}; {note}" if note else text.rstrip())
    return "\n".join(lines)
