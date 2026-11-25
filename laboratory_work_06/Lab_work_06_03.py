from random import randint

IN_NAME = "input_03.txt"
OUT_NAME = "output_03.txt"


def count_negative_in_zero_rows(matrix):
    count = 0
    for row in matrix:
        has_zero = False
        for value in row:
            if value == 0:
                has_zero = True
        if has_zero:
            for value in row:
                if value < 0:
                    count += 1
    return count


def find_saddle_points(matrix):
    points = []
    n = len(matrix)
    m = len(matrix[0])
    for i in range(n):
        row_min = matrix[i][0]
        for j in range(1, m):
            if matrix[i][j] < row_min:
                row_min = matrix[i][j]
        for j in range(m):
            if matrix[i][j] != row_min:
                continue
            col_max = matrix[0][j]
            for k in range(1, n):
                if matrix[k][j] > col_max:
                    col_max = matrix[k][j]
            if matrix[i][j] == col_max:
                points.append((i + 1, j + 1))
    return points


def read_matrix(fi):
    lines = []
    for line in fi:
        line = line.strip()
        if line != "" and not line.startswith("#"):
            lines.append(line)
    try:
        n, m = [int(s) for s in lines[0].split()]
        matrix = []
        for i in range(1, n + 1):
            row = [int(s) for s in lines[i].split()]
            if len(row) != m:
                return None
            matrix.append(row)
    except (ValueError, IndexError):
        return None
    if n < 1 or m < 1:
        return None
    return matrix


def write_matrix(fo, matrix):
    for row in matrix:
        for value in row:
            fo.write("{0:4d} ".format(value))
        fo.write("\n")


try:
    fi = open(IN_NAME, "rt", encoding="utf-8")
except FileNotFoundError:
    try:
        n = int(input("Файла {0} нет. Введите число строк N: "
                      .format(IN_NAME)))
        m = int(input("Введите число столбцов M: "))
    except ValueError:
        print("Некорректный ввод: нужно ввести целые числа")
        exit()
    if n < 1 or m < 1 or n > 20 or m > 20:
        print("Размеры матрицы должны быть от 1 до 20")
        exit()
    with open(IN_NAME, "wt", encoding="utf-8") as fh:
        fh.write("# n m, затем матрица\n{0} {1}\n".format(n, m))
        for i in range(n):
            fh.write(" ".join(str(randint(-5, 5)) for j in range(m)) + "\n")
    fi = open(IN_NAME, "rt", encoding="utf-8")

matrix = read_matrix(fi)
fi.close()

fo = open(OUT_NAME, "wt", encoding="utf-8")
if matrix is None:
    fo.write("Ошибка формата входного файла {0}\n".format(IN_NAME))
else:
    fo.write("Исходная матрица {0} x {1}:\n"
             .format(len(matrix), len(matrix[0])))
    write_matrix(fo, matrix)
    fo.write("Отрицательных элементов в строках с нулём: {0}\n"
             .format(count_negative_in_zero_rows(matrix)))
    points = find_saddle_points(matrix)
    if len(points) == 0:
        fo.write("Седловых точек нет\n")
    else:
        fo.write("Седловые точки (строка, столбец):\n")
        for row, col in points:
            fo.write("  ({0}, {1}), значение {2}\n"
                     .format(row, col, matrix[row - 1][col - 1]))
fo.close()
print("Результат записан в", OUT_NAME)
