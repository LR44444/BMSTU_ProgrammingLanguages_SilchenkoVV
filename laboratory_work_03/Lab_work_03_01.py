from math import sqrt

print('Введите Xbeg, Xend и Dx')
try:
    xb = float(input('Xbeg='))
    xe = float(input('Xend='))
    dx = float(input('Dx='))
except ValueError:
    print('Некорректный ввод: нужно ввести вещественные числа')
    exit()

if dx <= 0:
    print('Некорректные данные: шаг Dx должен быть больше 0')
    exit()
if xb > xe:
    print('Некорректные данные: Xbeg должно быть не больше Xend')
    exit()

lines = ["Xbeg={0: 7.2f} Xend={1: 7.2f}".format(xb, xe),
         "  Dx={0: 7.2f}".format(dx),
         "+--------+--------+",
         "I   X    I   Y    I",
         "+--------+--------+"]

xt = xb
while xt <= xe + 1e-9:
    if xt < -1:
        y = -xt - 1
    elif xt < 1:
        y = 0
    elif xt < 5:
        y = sqrt(4 - (xt - 3)**2)
    else:
        y = (5 - xt) / 2
    lines.append("I{0: 7.2f} I{1: 7.2f} I".format(xt, y))
    xt += dx
    if abs(xt) < 1e-9:
        xt = 0.0
lines.append("+--------+--------+")

for line in lines:
    print(line)
with open('Lab_work_03_01_result.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(lines) + "\n")
print("Результат записан в файл Lab_work_03_01_result.txt")
