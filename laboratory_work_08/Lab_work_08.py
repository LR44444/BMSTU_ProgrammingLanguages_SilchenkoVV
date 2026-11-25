from tkinter import Tk, Canvas, Label, Entry, Button, END
from tkinter.messagebox import askyesno, showwarning, showerror
from math import floor, ceil, log10

FILE_NAME = "rates_usd.txt"
COLORS = ("#d62728", "#1f77b4", "#2ca02c")
NAMES = ("Максимальный курс", "Минимальный курс", "Средний курс")
SUBDIV = 8


def read_rates(name):
    dates, r_max, r_min, r_avg = [], [], [], []
    with open(name, "rt", encoding="utf-8") as fh:
        for number, line in enumerate(fh, start=1):
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) != 4:
                raise ValueError("строка {0}: ожидаются дата и три числа"
                                 .format(number))
            try:
                vmax, vmin, vavg = (float(s.replace(",", "."))
                                    for s in parts[1:])
            except ValueError:
                raise ValueError("строка {0}: значение курса не число"
                                 .format(number))
            if not vmin <= vavg <= vmax:
                raise ValueError("строка {0}: должно быть мин <= сред <= макс"
                                 .format(number))
            dates.append(parts[0])
            r_max.append(vmax)
            r_min.append(vmin)
            r_avg.append(vavg)
    if len(dates) == 0:
        raise ValueError("в файле нет данных")
    return dates, r_max, r_min, r_avg


def nice_step(span, count):
    raw = span / count
    power = 10 ** floor(log10(raw))
    for k in (1, 2, 5, 10):
        if raw <= k * power:
            return k * power
    return 10 * power


def smooth(points):
    result = []
    n = len(points)
    for i in range(n - 1):
        p0 = points[max(i - 1, 0)]
        p1, p2 = points[i], points[i + 1]
        p3 = points[min(i + 2, n - 1)]
        for k in range(SUBDIV):
            t = k / SUBDIV
            t2, t3 = t * t, t * t * t
            x = 0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            result.append((x, y))
    result.append(points[-1])
    return result


def plot_rates(cv, dates, days, r_max, r_min, r_avg):
    cv.delete("all")
    width = int(cv.cget("width"))
    height = int(cv.cget("height"))
    left, right, top, bottom = 80, 30, 95, 90

    y_low, y_high = r_min[0], r_max[0]
    for i in range(days):
        if r_min[i] < y_low:
            y_low = r_min[i]
        if r_max[i] > y_high:
            y_high = r_max[i]
    span = (y_high - y_low) or 1.0
    step_y = nice_step(span, 8)
    y_low = floor((y_low - 0.05 * span) / step_y) * step_y
    y_high = ceil((y_high + 0.05 * span) / step_y) * step_y

    plot_w = width - left - right
    plot_h = height - top - bottom

    def px(i):
        if days == 1:
            return left + plot_w / 2
        return left + plot_w * i / (days - 1)

    def py(value):
        return top + plot_h * (y_high - value) / (y_high - y_low)

    cv.create_text(width / 2, 22, font=("Arial", 16, "bold"),
                   text="Динамика курса доллара за {0} дн.".format(days))
    cv.create_text(width / 2, 46, font=("Arial", 11), fill="#555555",
                   text="с {0} по {1}".format(dates[0], dates[days - 1]))

    value = y_low
    while value <= y_high + step_y / 2:
        y = py(value)
        cv.create_line(left, y, left + plot_w, y, fill="#dddddd")
        cv.create_line(left - 5, y, left, y, width=2)
        cv.create_text(left - 10, y, anchor="e", font=("Arial", 10),
                       text="{0:.2f}".format(value))
        value += step_y

    every = max(1, ceil(days * 60 / plot_w))
    for i in range(days):
        x = px(i)
        cv.create_line(x, top, x, top + plot_h, fill="#eeeeee")
        if i % every == 0:
            cv.create_line(x, top + plot_h, x, top + plot_h + 5, width=2)
            cv.create_text(x, top + plot_h + 10, anchor="ne", angle=45,
                           font=("Arial", 10), text=dates[i])

    cv.create_rectangle(left, top, left + plot_w, top + plot_h,
                        outline="black", width=2)
    cv.create_text(left + plot_w / 2, height - 12, font=("Arial", 12, "bold"),
                   text="Дата")
    cv.create_text(22, top + plot_h / 2, angle=90, font=("Arial", 12, "bold"),
                   text="Курс, руб. за 1 USD")

    for series, color in zip((r_max, r_min, r_avg), COLORS):
        points = [(px(i), py(series[i])) for i in range(days)]
        if days > 1:
            cv.create_line(smooth(points), fill=color, width=3)
        for x, y in points:
            cv.create_oval(x - 3, y - 3, x + 3, y + 3,
                           fill=color, outline=color)

    x0 = left + (plot_w - 3 * 230) / 2
    for k in range(3):
        x = x0 + 230 * k
        cv.create_line(x, top - 16, x + 30, top - 16, fill=COLORS[k], width=3)
        cv.create_text(x + 38, top - 16, anchor="w", font=("Arial", 11),
                       text=NAMES[k])


def draw():
    try:
        dates, r_max, r_min, r_avg = read_rates(FILE_NAME)
    except FileNotFoundError:
        showerror("Нет файла", "Не найден файл данных " + FILE_NAME)
        return
    except ValueError as error:
        showerror("Ошибка в файле данных", str(error))
        return
    try:
        days = int(ent_days.get())
    except ValueError:
        showwarning("Ошибка ввода", "Количество дней должно быть целым числом")
        return
    if days < 1:
        showwarning("Ошибка ввода", "Количество дней должно быть не меньше 1")
        return
    if days > len(dates):
        showwarning("Мало данных", "В файле только {0} дн., будут показаны все"
                    .format(len(dates)))
        days = len(dates)
        ent_days.delete(0, END)
        ent_days.insert(0, str(days))
    plot_rates(cv, dates, days, r_max, r_min, r_avg)


def window_deleted():
    if askyesno("Выход", "Завершить работу?"):
        root.destroy()


if __name__ == "__main__":
    root = Tk()
    root.title("Лабораторная работа 8. Курс доллара")
    root.protocol("WM_DELETE_WINDOW", window_deleted)

    max_x = int(root.winfo_screenwidth() * 0.7)
    max_y = int(root.winfo_screenheight() * 0.7)
    cv = Canvas(root, width=max_x, height=max_y, bg="white")
    cv.grid(row=0, columnspan=4)

    Label(root, text="Количество дней:", fg="blue",
          font="Arial 12").grid(row=1, column=0, sticky="e")
    ent_days = Entry(root, width=6, font="Arial 12")
    ent_days.grid(row=1, column=1, sticky="w")
    ent_days.insert(0, "20")
    Button(root, width=20, bg="#ccc", text="Построить",
           command=draw).grid(row=1, column=2)
    Button(root, width=20, bg="#ccc", text="Выход",
           command=window_deleted).grid(row=1, column=3)

    draw()
    root.mainloop()
