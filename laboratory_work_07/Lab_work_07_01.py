import turtle as tr
from math import sqrt
from Lab_work_07_plot import Plot, ask_float


def fun19(x):
    if x < -1:
        y = -x - 1
    elif x < 1:
        y = 0
    elif x < 5:
        y = sqrt(max(0.0, 4 - (x - 3) ** 2))
    else:
        y = -(x - 5) / 2
    return y


def main(xb=None, xe=None, nmax=1000):
    if xb is None or xe is None:
        print("График функции из ЛР №2, задание 1, вариант 19")
        xb = ask_float("Xнач", -3)
        xe = ask_float("Xкон", 7)
        while xe <= xb:
            print("  Xкон должно быть больше Xнач")
            xe = ask_float("Xкон", xb + 10)

    dx = (xe - xb) / nmax
    pts, ys = [], []
    for i in range(nmax + 1):
        x = xb + i * dx
        y = fun19(x)
        pts.append((x, y))
        ys.append(y)
    ymin, ymax = min(ys), max(ys)
    if ymax - ymin < 1e-9:
        ymin, ymax = ymin - 1, ymax + 1

    sub = ("Вариант 19: прямая, отрезок оси, полуокружность, прямая. "
           "Шаг по X = {0:.4g}, точек: {1}".format(dx, nmax + 1))
    pl = Plot(xb, xe, ymin, ymax,
              "Лабораторная работа №7. Задание 1: график функции y = f(x)",
              equal=True, subtitle=sub)
    pl.draw_title()
    pl.draw_grid()
    pl.draw_axes("X", "Y")
    pl.polyline(pts, "green", 3)
    pl.finish()


if __name__ == "__main__":
    main()
    tr.done()
