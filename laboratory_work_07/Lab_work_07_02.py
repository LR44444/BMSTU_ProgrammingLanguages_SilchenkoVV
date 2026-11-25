from math import pi, cos, sin
from random import uniform
import turtle as tr
from Lab_work_07_plot import Plot, ask_float, ask_int

N_LIMIT = 10000


def in_region(x, y, r):
    in_square = ((0 <= x <= 2 * r) and (0 <= y <= 2 * r)
                 and (x ** 2 + y ** 2 >= r ** 2))
    in_triangle = (x <= 0) and (y <= 0) and (x + y >= -2 * r)
    return in_square or in_triangle


def real_area(r):
    return r * r * (6 - pi / 4)


def num(v, digits):
    if abs(v) >= 1e7:
        return "{0:.6g}".format(v)
    return "{0:.{1}f}".format(v, digits)


def main(r=None, n=None):
    if r is None or n is None:
        print("Метод Монте-Карло: площадь фигуры варианта 19")
        r = ask_float("Параметр R", 2, 1e-6)
        n = ask_int("Число испытаний N (1..{0})".format(N_LIMIT),
                    N_LIMIT, 1, N_LIMIT)
    n = max(1, min(int(n), N_LIMIT))

    lo, hi = -2 * r, 2 * r
    pts_in, pts_out = [], []
    for _ in range(n):
        x, y = uniform(lo, hi), uniform(lo, hi)
        (pts_in if in_region(x, y, r) else pts_out).append((x, y))
    nf = len(pts_in)

    s_box = (hi - lo) ** 2
    s_est = s_box * nf / n
    s_real = real_area(r)
    percent = s_est / s_real * 100
    deviation = percent - 100

    rows = [
        ("Результаты", True),
        ("R = {0:g}".format(r), False),
        ("N = {0}".format(n), False),
        ("Nf = {0}".format(nf), False),
        ("S описанного квадрата = " + num(s_box, 3), False),
        ("Sf (Монте-Карло) = " + num(s_est, 4), False),
        ("S реальная = " + num(s_real, 4), False),
        ("Sf / S реальная = {0:.2f} %".format(percent), True),
        ("Отклонение = {0:+.2f} %".format(deviation), True),
    ]
    panel = int(max(len(t) for t, _ in rows) * 0.8 * 12) + 110

    sub = "R = {0:g}, точек: {1}, попало в фигуру: {2}".format(r, n, nf)
    pl = Plot(lo, hi, lo, hi,
              "Лабораторная работа №7. Задание 2: метод Монте-Карло, "
              "вариант 19",
              equal=True, pad=(70, max(340, panel), 100, 60),
              min_size=(980, 560),
              subtitle=sub)
    pl.draw_title()
    pl.draw_grid()

    for x, y in pts_out:
        pl.dot(x, y, 3, "#ffccff")
    for x, y in pts_in:
        pl.dot(x, y, 3, "green")

    arc = [(r * cos(pi / 2 * i / 60), r * sin(pi / 2 * i / 60))
           for i in range(61)]
    pl.polyline([(0, 2 * r), (2 * r, 2 * r), (2 * r, 0)] + arc[:1] + [None],
                "blue", 2)
    pl.polyline(arc, "blue", 2)
    pl.polyline([(0, r), (0, 2 * r)], "blue", 2)
    pl.polyline([(0, 0), (-2 * r, 0), (0, -2 * r), (0, 0)], "blue", 2)
    pl.polyline([(lo, lo), (hi, lo), (hi, hi), (lo, hi), (lo, lo)], "gray", 1)
    pl.draw_axes("X", "Y")

    tx = hi + pl.wx(75)
    y0 = hi - pl.wy(4)
    line = pl.fpx * 1.15
    for i, (s, bold) in enumerate(rows):
        pl.text(tx, y0 - pl.wy(line * (i + 1)), s, size=pl.fs + 2, bold=bold)

    ly = y0 - pl.wy(line * (len(rows) + 2))
    for i, (col, name) in enumerate([("green", "точка попала в фигуру"),
                                     ("#ff99ff", "точка не попала"),
                                     ("blue", "граница фигуры")]):
        yy = ly - pl.wy(line * i)
        if i < 2:
            pl.dot(tx + pl.wx(8), yy + pl.wy(pl.fpx * 0.45), 8, col)
        else:
            yl = yy + pl.wy(pl.fpx * 0.45)
            pl.segment(tx, yl, tx + pl.wx(16), yl, col, 3)
        pl.text(tx + pl.wx(24), yy, name, size=pl.fs + 1)
    pl.finish()

    print("R = {0:g}, N = {1}, Nf = {2}".format(r, n, nf))
    print("Sf = {0:.4f}, S реальная = {1:.4f}, Sf/S = {2:.2f} % "
          "(отклонение {3:+.2f} %)".format(s_est, s_real, percent, deviation))


if __name__ == "__main__":
    main()
    tr.done()
