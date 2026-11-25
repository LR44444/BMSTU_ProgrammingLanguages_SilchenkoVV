print('Введите Xbeg, Xend, Dx и Eps')
try:
    xb = float(input('Xbeg='))
    xe = float(input('Xend='))
    dx = float(input('Dx='))
    eps = float(input('Eps='))
except ValueError:
    print('Некорректный ввод: нужно ввести вещественные числа')
    exit()

if not (-1 < xb < 1 and -1 < xe < 1) or xb > xe:
    print('Некорректные данные: -1 < Xbeg <= Xend < 1')
    exit()
if dx <= 0 or eps <= 0:
    print('Некорректные данные: Dx и Eps должны быть больше 0')
    exit()

print("Xbeg={0: 5.2f} Xend={1: 5.2f} Dx={2: 4.2f} Eps={3}"
      .format(xb, xe, dx, eps))
print("+--------+----------+-----+")
print("I   X    I    Y     I  N  I")
print("+--------+----------+-----+")
xt = xb
while xt <= xe + 1e-9:
    an = xt
    n = 0
    y = an
    while True:
        k = (xt**2) * (2*n + 1)**2 / ((2*n + 2) * (2*n + 3))
        an = an * k
        y = y + an
        n = n + 1
        if abs(an) < eps:
            break
    print("I{0: 7.2f} I{1: 9.5f} I{2: 4} I".format(xt, y, n + 1))
    xt = xt + dx
    if abs(xt) < 1e-9:
        xt = 0.0
print("+--------+----------+-----+")
