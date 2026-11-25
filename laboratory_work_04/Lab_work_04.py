from random import uniform

try:
    n = int(input("Введите количество элементов массива (5 <= N <= 30) N: "))
except ValueError:
    print("Некорректный ввод: нужно ввести целое число")
    exit()
if n > 30:
    n = 30
elif n < 5:
    n = 5

arr = []
for i in range(n):
    arr.append(uniform(-5, 5))

print("Начальное состояние")
for i in range(n):
    print("{0: 7.3f}".format(arr[i]), end=" ")
print()

prod = 1.0
count_neg = 0
for i in range(n):
    if arr[i] < 0:
        prod = prod * arr[i]
        count_neg += 1
if count_neg == 0:
    print("Отрицательных элементов нет, произведение не определено")
else:
    print("Произведение отрицательных элементов ({0} шт.): {1:.4f}"
          .format(count_neg, prod))

imax = 0
for i in range(1, n):
    if arr[i] > arr[imax]:
        imax = i
asum = 0.0
for i in range(imax):
    if arr[i] > 0:
        asum = asum + arr[i]
print("Максимальный элемент: arr[{0}] = {1:.3f}".format(imax, arr[imax]))
print("Сумма положительных элементов до максимального: {0:.4f}".format(asum))

for i in range(n // 2):
    arr[i], arr[n - 1 - i] = arr[n - 1 - i], arr[i]

print("Массив в обратном порядке")
for i in range(n):
    print("{0: 7.3f}".format(arr[i]), end=" ")
print()
