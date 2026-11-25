from random import uniform

IN_NAME = "input_02.txt"
OUT_NAME = "output_02.txt"


def process(arr, fo):
    n = len(arr)
    fo.write("Исходный массив:\n")
    for i in range(n):
        fo.write("{0: 8.3f}".format(arr[i]))
    fo.write("\n")

    prod = 1.0
    count_neg = 0
    for i in range(n):
        if arr[i] < 0:
            prod = prod * arr[i]
            count_neg += 1
    if count_neg == 0:
        fo.write("Произведение отрицательных элементов: их нет\n")
    else:
        fo.write("Произведение отрицательных элементов: {0:.4f}\n"
                 .format(prod))

    imax = 0
    for i in range(1, n):
        if arr[i] > arr[imax]:
            imax = i
    asum = 0.0
    for i in range(imax):
        if arr[i] > 0:
            asum = asum + arr[i]
    fo.write("Максимальный элемент: arr[{0}] = {1:.3f}\n"
             .format(imax, arr[imax]))
    fo.write("Сумма положительных элементов до максимального: {0:.4f}\n"
             .format(asum))

    for i in range(n // 2):
        arr[i], arr[n - 1 - i] = arr[n - 1 - i], arr[i]
    fo.write("Массив в обратном порядке:\n")
    for i in range(n):
        fo.write("{0: 8.3f}".format(arr[i]))
    fo.write("\n\n")


try:
    fi = open(IN_NAME, "rt", encoding="utf-8")
except FileNotFoundError:
    try:
        n = int(input("Файла {0} нет. Введите N (5 <= N <= 30): "
                      .format(IN_NAME)))
    except ValueError:
        print("Некорректный ввод: нужно ввести целое число")
        exit()
    if n > 30:
        n = 30
    elif n < 5:
        n = 5
    with open(IN_NAME, "wt", encoding="utf-8") as fh:
        fh.write("# n  a1 a2 ... an\n")
        fh.write("{0} ".format(n))
        for i in range(n):
            fh.write("{0:.3f} ".format(uniform(-5, 5)))
        fh.write("\n")
    fi = open(IN_NAME, "rt", encoding="utf-8")

fo = open(OUT_NAME, "wt", encoding="utf-8")
count = 0
for line in fi:
    line = line.strip()
    if line == "" or line.startswith("#"):
        continue
    count += 1
    fo.write("=== Набор {0} ===\n".format(count))
    try:
        items = line.split()
        n = int(items[0])
        arr = [float(s) for s in items[1:]]
        if n < 1 or len(arr) != n:
            raise ValueError
    except ValueError:
        fo.write("Ошибка в строке файла: ожидается n и затем n чисел\n\n")
        continue
    process(arr, fo)
fi.close()
fo.close()
print("Наборов обработано: {0}.".format(count))
print("Результат записан в", OUT_NAME)
