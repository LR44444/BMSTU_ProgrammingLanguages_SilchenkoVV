IN_NAME = "input_01.txt"
OUT_NAME = "output_01.txt"


def function_1(a):
    skobka = (1 + a + a ** 2) / (2 * a + a ** 2) + 2 \
             - (1 - a + a ** 2) / (2 * a - a ** 2)
    return (5 - 2 * a ** 2) / skobka


def function_2(a):
    return (4 - a ** 2) / 2


try:
    fi = open(IN_NAME, "rt", encoding="utf-8")
except FileNotFoundError:
    print("Не найден входной файл", IN_NAME)
    exit()
fo = open(OUT_NAME, "wt", encoding="utf-8")

fo.write("+==========+==========+==========+\n")
fo.write("I    A     I    Z1    I    Z2    I\n")
fo.write("+==========+==========+==========+\n")
count = 0
for line in fi:
    line = line.strip()
    if line == "" or line.startswith("#"):
        continue
    try:
        a = float(line.split()[0])
    except ValueError:
        fo.write("I{0:<19} : не число I\n".format(line[:19]))
        continue
    try:
        z1 = function_1(a)
    except (ZeroDivisionError, OverflowError):
        fo.write("I {0: 8.3f} I{1:^21}I\n".format(a, "не определено"))
    else:
        fo.write("I {0: 8.3f} I {1: 8.4f} I {2: 8.4f} I\n"
                 .format(a, z1, function_2(a)))
    fo.write("+----------+----------+----------+\n")
    count += 1
fi.close()
fo.close()
print("Обработано значений: {0}.".format(count))
print("Результат записан в", OUT_NAME)
