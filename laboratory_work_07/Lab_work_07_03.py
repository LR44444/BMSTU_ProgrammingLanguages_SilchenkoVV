from math import asin
import turtle as tr
from Lab_work_07_plot import Plot, ask_float

MAX_TERMS = 1000000


def arcsin_series(x, eps):
    an = x
    y = an
    count = 1
    n = 0
    while True:
        k = x ** 2 * (2 * n + 1) ** 2 / ((2 * n + 2) * (2 * n + 3))
        an = an * k
        y = y + an
        count += 1
        n += 1
        if abs(an) < eps or count >= MAX_TERMS:
            break
    return y, count


X_LIMIT = 0.999
MAX_POINTS = 4000


def main(xb=None, xe=None, dx=None, eps=None):
    if xb is None:
        print("График arcsin(x) через ряд, |x| < 1")
        xb = ask_float("Xнач", -0.99, -X_LIMIT, X_LIMIT)
        xe = ask_float("Xкон", 0.99, -X_LIMIT, X_LIMIT)
        while xe <= xb:
            print("  Xкон должно быть больше Xнач")
            xe = ask_float("Xкон", min(X_LIMIT, xb + 1), -X_LIMIT, X_LIMIT)
        dx = ask_float("Шаг dx", round((xe - xb) / 200, 4) or 0.01, 1e-6)
        eps = ask_float("Точность eps", 0.001, 1e-12, 1.0)

    dx = max(dx, (xe - xb) / MAX_POINTS)
    n_pts = int(round((xe - xb) / dx))
    pts, ref, vals = [], [], []
    max_terms, x_at_max, max_dev = 0, xb, 0.0
    for i in range(n_pts + 1):
        x = min(xb + i * dx, xe)
        y, terms = arcsin_series(x, eps)
        pts.append((x, y))
        ref.append((x, asin(x)))
        vals.append(y)
        vals.append(asin(x))
        max_dev = max(max_dev, abs(y - asin(x)))
        if terms > max_terms:
            max_terms, x_at_max = terms, x

    sub = ("Ряд до |a_n| < eps = {0:g};  X от {1:g} до {2:g}, "
           "шаг {3:.4g};  макс. число членов: {4} (x = {5:.3g});  "
           "макс. отклонение от asin: {6:.2g}"
           .format(eps, xb, xe, dx, max_terms, x_at_max, max_dev))
    pl = Plot(xb, xe, min(vals), max(vals),
              "Лабораторная работа №7. Задание 3: arcsin(x) через ряд",
              equal=False, subtitle=sub)
    pl.draw_title()
    pl.draw_grid()
    pl.draw_axes("X", "arcsin(x)")
    pl.polyline(ref, "#999999", 1)
    pl.polyline(pts, "blue", 3)
    pl.finish()


if __name__ == "__main__":
    main()
    tr.done()
