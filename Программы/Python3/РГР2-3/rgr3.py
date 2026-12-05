import random
import tkinter as tk

icons = [
    "", "", "", "", "", "",
    "", "", "", "", "", "",
    "", "", "", "", "", "",
]

bg_main = "#1e1e2e"
bg_dark = "#181825"
bg_card = "#313244"
fg_main = "#cdd6f4"
fg_muted = "#a6adc8"
col_title = "#cba6f7"
col_active = "#f9e2af"
col_ok = "#a6e3a1"
col_err = "#f38ba8"
col_time = "#89b4fa"

root = tk.Tk()
root.title("XD Memory")
root.configure(bg=bg_main)
root.option_add("*Font", "Monocraft 14")

size = 4
field = []
opened = []
matched = []
moves = 0
sec = 0
started = False
locked = False


def tick():
    global sec
    if started:
        sec += 1
        m = sec // 60
        s = sec % 60
        timer_label.config(text=f" {m:02d}:{s:02d}")
        root.after(1000, tick)


def hide_pair(i1, i2):
    global opened, locked
    buttons[i1].config(text="", bg=bg_card, fg=fg_muted)
    buttons[i2].config(text="", bg=bg_card, fg=fg_muted)
    opened = []
    locked = False


def check_pair():
    global opened, locked, started
    i1, i2 = opened[0], opened[1]

    if field[i1] == field[i2]:
        buttons[i1].config(bg=col_ok, fg=bg_main)
        buttons[i2].config(bg=col_ok, fg=bg_main)
        matched.append(i1)
        matched.append(i2)
        opened = []
        locked = False

        if len(matched) == len(field):
            started = False
            status_label.config(text=f" Победа! Ходов: {moves}", fg=col_ok)
    else:
        buttons[i1].config(bg=col_err, fg=bg_main)
        buttons[i2].config(bg=col_err, fg=bg_main)
        root.after(1000, lambda: hide_pair(i1, i2))


def click_card(i):
    global started, moves, locked

    if locked or i in opened or i in matched:
        return

    if not started:
        started = True
        root.after(1000, tick)

    buttons[i].config(text=field[i], bg=col_active, fg=bg_main)
    opened.append(i)

    if len(opened) == 2:
        moves += 1
        moves_label.config(text=f" Ходы: {moves}")
        locked = True
        check_pair()


def make_board():
    global field, buttons, opened, matched, moves, sec, started, locked

    for b in buttons:
        b.destroy()
    buttons = []

    pairs = icons[: (size * size) // 2]
    field = pairs * 2
    random.shuffle(field)

    opened = []
    matched = []
    moves = 0
    sec = 0
    started = False
    locked = False

    moves_label.config(text=" Ходы: 0")
    timer_label.config(text=" 00:00")
    status_label.config(text="Найди все пары", fg=fg_muted)

    for r in range(size):
        for c in range(size):
            idx = r * size + c
            btn = tk.Button(
                grid_frame,
                text="",
                bg=bg_card,
                fg=fg_muted,
                bd=3,
                width=3,
                command=lambda x=idx: click_card(x),
            )
            btn.grid(row=r, column=c, padx=4, pady=4)
            buttons.append(btn)


def set_size(new_size):
    global size
    size = new_size
    if size == 4:
        btn_4.config(bg=col_active, fg=bg_main)
        btn_6.config(bg=bg_card, fg=fg_main)
    else:
        btn_6.config(bg=col_active, fg=bg_main)
        btn_4.config(bg=bg_card, fg=fg_main)
    make_board()


buttons = []

title_label = tk.Label(root, text=" Найди пару", bg=bg_main, fg=col_title)
title_label.grid(row=0, column=0, columnspan=6, pady=(15, 8))

btn_4 = tk.Button(
    root,
    text=" 4x4",
    bg=col_active,
    fg=bg_main,
    bd=3,
    command=lambda: set_size(4),
)
btn_4.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

btn_6 = tk.Button(
    root,
    text=" 6x6",
    bg=bg_card,
    fg=fg_main,
    bd=3,
    command=lambda: set_size(6),
)
btn_6.grid(row=1, column=2, columnspan=2, padx=5, pady=5, sticky="ew")

btn_reset = tk.Button(
    root,
    text=" Сброс",
    bg=bg_card,
    fg=col_err,
    bd=3,
    command=make_board,
)
btn_reset.grid(row=1, column=4, columnspan=2, padx=5, pady=5, sticky="ew")

moves_label = tk.Label(root, text=" Ходы: 0", bg=bg_main, fg=fg_main)
moves_label.grid(row=2, column=0, columnspan=3, pady=5)

timer_label = tk.Label(root, text=" 00:00", bg=bg_main, fg=col_time)
timer_label.grid(row=2, column=3, columnspan=3, pady=5)

grid_frame = tk.Frame(root, bg=bg_main)
grid_frame.grid(row=3, column=0, columnspan=6, padx=15, pady=5)

status_label = tk.Label(
    root,
    text="Найди все пары",
    bg=bg_dark,
    fg=fg_muted,
    bd=4,
    pady=10,
)

make_board()
status_label.grid(
    row=4, column=0, columnspan=6, pady=(10, 15), padx=15, sticky="ew"
)

root.mainloop()