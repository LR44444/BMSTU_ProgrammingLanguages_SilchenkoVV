import math
import turtle as tr

FONT = "Arial"
WINDOW_BORDER = 20
K_BOLD, K_NORMAL = 0.80, 0.62


def ask_float(prompt, default, lo=None, hi=None):
    while True:
        s = input("{0} [{1}]: ".format(prompt, default)).strip()
        s = s.replace(",", ".")
        if s == "":
            return float(default)
        try:
            v = float(s)
        except ValueError:
            print("  Нужно ввести число, например 2.5")
            continue
        if lo is not None and v < lo:
            print("  Значение не может быть меньше", lo)
            continue
        if hi is not None and v > hi:
            print("  Значение не может быть больше", hi)
            continue
        return v


def ask_int(prompt, default, lo, hi):
    return int(round(ask_float(prompt, default, lo, hi)))


def nice_step(span, max_count, min_count=2):
    max_count = max(min_count, max_count)
    raw = span / max_count
    p = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 5, 10):
        if raw <= m * p * (1 + 1e-12):
            return m * p
    return 10 * p


def tick_values(lo, hi, step):
    k = math.ceil(lo / step - 1e-9)
    vals = []
    while k * step <= hi + step * 1e-9:
        vals.append(round(k * step, 10))
        k += 1
    return vals


def fmt_tick(v, step):
    if step >= 1 or abs(v - round(v)) < 1e-9 and step >= 0.999:
        return "{0:d}".format(int(round(v)))
    d = max(0, -int(math.floor(math.log10(step) + 1e-9)))
    s = "{0:.{1}f}".format(v + 0.0, d)
    return "0" if float(s) == 0 else s


class Plot:
    def __init__(self, xmin, xmax, ymin, ymax, title, equal=True,
                 pad=(70, 70, 100, 60), min_size=(560, 420),
                 screen_frac=(0.92, 0.86), font_size=10, subtitle=None):
        if xmax <= xmin:
            xmax = xmin + 1.0
        if ymax <= ymin:
            ymax = ymin + 1.0
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.title = title
        self.subtitle = subtitle
        self.pad = pad
        self.fs = font_size
        self.fpx = font_size * 1.8

        tr.Screen()
        cv = tr.getcanvas()
        sw, sh = cv.winfo_screenwidth(), cv.winfo_screenheight()
        max_w, max_h = int(sw * screen_frac[0]), int(sh * screen_frac[1])

        pl, pr, pt, pb = pad
        dw, dh = xmax - xmin, ymax - ymin

        if equal:
            s = min((max_w - WINDOW_BORDER - pl - pr) / dw,
                    (max_h - WINDOW_BORDER - pt - pb) / dh)
            w = int(dw * s + pl + pr + WINDOW_BORDER)
            h = int(dh * s + pt + pb + WINDOW_BORDER)
            need = max(len(title) * K_BOLD * (font_size + 6),
                       len(subtitle or "") * K_NORMAL * (font_size + 1)) + 40
            w = min(max(w, min_size[0], int(need)), max_w)
            h = min(max(h, min_size[1]), max_h)
        else:
            w, h = max_w, max_h

        tr.setup(w, h, max(0, (sw - w) // 2), max(0, (sh - h) // 2 - 20))
        tr.title(title)
        tr.update()

        cw = tr.window_width() - WINDOW_BORDER
        ch = tr.window_height() - WINDOW_BORDER
        avail_w, avail_h = cw - pl - pr, ch - pt - pb
        if equal:
            self.sx = self.sy = min(avail_w / dw, avail_h / dh)
        else:
            self.sx, self.sy = avail_w / dw, avail_h / dh

        extra_x = avail_w - dw * self.sx
        extra_y = avail_h - dh * self.sy
        self.left = xmin - (pl + extra_x / 2) / self.sx
        self.right = xmax + (pr + extra_x / 2) / self.sx
        self.bottom = ymin - (pb + extra_y / 2) / self.sy
        self.top = ymax + (pt + extra_y / 2) / self.sy

        tr.setworldcoordinates(self.left, self.bottom, self.right, self.top)
        tr.hideturtle()
        tr.tracer(0, 0)
        tr.penup()

        self.ax = min(max(0.0, xmin), xmax)
        self.ay = min(max(0.0, ymin), ymax)

    def wx(self, px):
        return px / self.sx

    def wy(self, px):
        return px / self.sy

    def text(self, x, y, s, size=None, bold=False, align="left",
             color="black"):
        tr.penup()
        tr.goto(x, y)
        tr.pencolor(color)
        tr.write(s, align=align,
                 font=(FONT, size or self.fs, "bold" if bold else "normal"))

    def polyline(self, pts, color="black", width=1):
        tr.pencolor(color)
        tr.pensize(width)
        tr.penup()
        pen_down = False
        for p in pts:
            if p is None:
                tr.penup()
                pen_down = False
                continue
            tr.goto(p[0], p[1])
            if not pen_down:
                tr.pendown()
                pen_down = True
        tr.penup()

    def segment(self, x1, y1, x2, y2, color="black", width=1):
        self.polyline([(x1, y1), (x2, y2)], color, width)

    def dot(self, x, y, size, color):
        tr.penup()
        tr.goto(x, y)
        tr.dot(size, color)

    def _arrow(self, x, y, horizontal):
        L, Wd = 14, 4.5
        if horizontal:
            pts = [(x, y),
                   (x - self.wx(L), y + self.wy(Wd)),
                   (x - self.wx(L), y - self.wy(Wd))]
        else:
            pts = [(x, y),
                   (x - self.wx(Wd), y - self.wy(L)),
                   (x + self.wx(Wd), y - self.wy(L))]
        tr.pencolor("black")
        tr.fillcolor("black")
        tr.penup()
        tr.goto(*pts[0])
        tr.begin_fill()
        tr.pendown()
        for p in pts[1:] + [pts[0]]:
            tr.goto(*p)
        tr.end_fill()
        tr.penup()

    def _ticks(self, xstep=None, ystep=None):
        dx, dy = self.xmax - self.xmin, self.ymax - self.ymin
        xs = xstep or nice_step(dx, int(self.sx * dx / 70), 6)
        ys = ystep or nice_step(dy, int(self.sy * dy / 38), 5)
        self.xstep, self.ystep = xs, ys
        return (xs, ys, tick_values(self.xmin, self.xmax, xs),
                tick_values(self.ymin, self.ymax, ys))

    def draw_grid(self, xstep=None, ystep=None):
        xs, ys, xt, yt = self._ticks(xstep, ystep)
        for v in xt:
            self.segment(v, self.ymin, v, self.ymax, "#dddddd", 1)
        for v in yt:
            self.segment(self.xmin, v, self.xmax, v, "#dddddd", 1)

    def draw_axes(self, xname="X", yname="Y", xstep=None, ystep=None):
        xs, ys, xt, yt = self._ticks(xstep, ystep)

        ax_end = self.xmax + self.wx(22)
        ay_end = self.ymax + self.wy(22)
        self.segment(self.xmin, self.ay, ax_end, self.ay, "black", 2)
        self.segment(self.ax, self.ymin, self.ax, ay_end, "black", 2)
        self._arrow(ax_end + self.wx(4), self.ay, True)
        self._arrow(self.ax, ay_end + self.wy(4), False)

        tick = 5
        for v in xt:
            self.segment(v, self.ay - self.wy(tick), v,
                         self.ay + self.wy(tick), "black", 1)
            if abs(v) < xs * 1e-6 and self.ax == 0 and self.ay == 0:
                continue
            self.text(v, self.ay - self.wy(tick + 3 + self.fpx),
                      fmt_tick(v, xs), align="center")
        for v in yt:
            self.segment(self.ax - self.wx(tick), v,
                         self.ax + self.wx(tick), v, "black", 1)
            on_axis = abs(v - self.ay) < ys * 1e-6
            if on_axis and self.ax == 0 and self.ay == 0:
                continue
            if on_axis:
                yy = v + self.wy(3)
            else:
                yy = v - self.wy(self.fpx * 0.5)
            self.text(self.ax - self.wx(tick + 4), yy,
                      fmt_tick(v, ys), align="right")
        if self.ax == 0 and self.ay == 0:
            self.text(self.ax - self.wx(tick + 4),
                      self.ay - self.wy(tick + 3 + self.fpx), "0",
                      align="right")

        dy_name = self.wy(self.fpx * 0.5)
        self.text(ax_end + self.wx(12), self.ay - dy_name, xname,
                  size=self.fs + 4, bold=True)
        self.text(self.ax + self.wx(12), ay_end - dy_name, yname,
                  size=self.fs + 4, bold=True)

    def _fit_size(self, s, size, k):
        avail = tr.window_width() - 30
        if len(s) * k * size > avail:
            size = max(6, int(avail / (len(s) * k)))
        return size

    def draw_title(self, subtitle=None):
        cx = (self.left + self.right) / 2
        subtitle = subtitle or self.subtitle
        size = self._fit_size(self.title, self.fs + 6, K_BOLD)
        self.text(cx, self.top - self.wy(34), self.title,
                  size=size, bold=True, align="center")
        if subtitle:
            size = self._fit_size(subtitle, self.fs + 1, K_NORMAL)
            self.text(cx, self.top - self.wy(58), subtitle,
                      size=size, align="center", color="#444444")

    def finish(self):
        tr.update()
