def function_1(a):
    skobka = (1 + a + a ** 2) / (2 * a + a ** 2) + 2 \
             - (1 - a + a ** 2) / (2 * a - a ** 2)
    return (5 - 2 * a ** 2) / skobka


def function_2(a):
    return (4 - a ** 2) / 2


if __name__ == "__main__":
    try:
        a = float(input("Введите параметр a: "))
    except ValueError:
        print("Некорректный ввод: нужно ввести вещественное число")
        exit()

    try:
        z1 = function_1(a)
    except ZeroDivisionError:
        print("При a = {0:.2f} выражение z1 не определено".format(a))
        exit()

    z2 = function_2(a)
    print("a = {0:.2f}".format(a))
    print("z1 = {0:.4f}".format(z1))
    print("z2 = {0:.4f}".format(z2))
