from random import randint


def create_matrix(n, m, low, high):
    matrix = []
    for i in range(n):
        matrix.append([])
        for j in range(m):
            matrix[i].append(randint(low, high))
    return matrix


def print_matrix(matrix):
    for row in matrix:
        for value in row:
            print("{0:4d}".format(value), end=" ")
        print()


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


def main():
    try:
        n = int(input("Введите количество строк N: "))
        m = int(input("Введите количество столбцов M: "))
    except ValueError:
        print("Некорректный ввод: нужно ввести целые числа")
        return
    if n < 1 or m < 1 or n > 20 or m > 20:
        print("Размеры матрицы должны быть от 1 до 20")
        return

    matrix = create_matrix(n, m, -5, 5)
    print("Исходная матрица {0} x {1}:".format(n, m))
    print_matrix(matrix)

    count = count_negative_in_zero_rows(matrix)
    print("Отрицательных элементов в строках с нулём: {0}".format(count))

    points = find_saddle_points(matrix)
    if len(points) == 0:
        print("Седловых точек нет")
    else:
        print("Седловые точки (строка, столбец):")
        for row, col in points:
            print("  ({0}, {1}), значение {2}"
                  .format(row, col, matrix[row - 1][col - 1]))


if __name__ == "__main__":
    main()
