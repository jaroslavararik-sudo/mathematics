
import customtkinter as ctk
import math
import tkinter as tk

mode = 1
eng_buttons = []

keys1 = [
    "C", "Back", "%", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",
    "1", "2", "3", "+",
    "√", "0", ".", "=",
    "(", "<", ">", ")"
]

keys2 = [
    "sin", "cos", "tan", "log",
    "ln", "π", "1/x", "e",
    "eˣ", "x²", "xʸ", "2ˣ",
    "∛", "x!", "x³", "sin⁻¹",
    "cos⁻¹", "√",  "tan⁻¹", "*",
    "Go", "<",">", "=",
]
keys3 = [
    "sinh", "cosh", "tanh", "С",
    "sinh⁻¹", "cosh⁻¹", "tanh⁻¹", "Back",
    "7", "8", "9", "*",
    "4", "5", "6", "0",
    "1", "2", "3", "/",
    "Go", "<",">", "=",


]

def set_screen(value):
    screen.delete(0, "end")
    screen.insert(0, str(value))


def update_eng_buttons():
    for i, btn in enumerate(eng_buttons):
        if mode == 2:
            if i < len(keys2):
                key = keys2[i]
                btn.configure(text=key, state="normal", command=lambda k=key: press(k))
            else:
                btn.configure(text="", state="disabled")
        elif mode == 3:
            if i < len(keys3):
                key = keys3[i]
                btn.configure(text=key, state="normal", command=lambda k=key: press(k))
            else:
                btn.configure(text="", state="disabled")
        else:
            key = keys1[i]
            btn.configure(text=key, state="normal", command=lambda k=key: press(k))


def press(key):
    global mode

    if key == ">":
        mode = 2
        update_eng_buttons()
        return

    if key == "Go":
        mode = 1
        update_eng_buttons()
        return

    if key == "<":
        mode = 3
        update_eng_buttons()
        return

    if key == "=":
        try:
            expr = screen.get()
            result = eval(expr, {"__builtins__": None}, {"math": math})
            set_screen(result)
        except Exception:
            set_screen("Error")
    elif key == "C":
        screen.delete(0, "end")
    elif key == "√":
        x = float(screen.get())
        if x >= 0:
            screen.delete(0, "end")
            screen.insert(0, math.sqrt(x))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")

    elif key == "%":
        x = float(screen.get())
        x = float(x / 100)
        screen.delete(0, "end")
        screen.insert(0, x)
    elif key == "Back":
        lenght = len(screen.get())
        if lenght > 0:
            screen.delete(lenght - 1, "end")
    elif key == "sin":
        x = float(screen.get())
        rad = math.radians(x)
        ras = round(math.sin(rad), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "cos":
        x = float(screen.get())
        rad = math.radians(x)
        ras = round(math.cos(rad), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "tan":
        x = float(screen.get())
        rad = math.radians(x)
        ras = round(math.tan(rad), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "log":
        x = float(screen.get())
        if x > 0:
            ras = round(math.log10(x), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    elif key == "ln":
        x = float(screen.get())
        if x > 0:
            ras = round(math.log(x), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    elif key == "π":
        ras = round(math.pi, 10)
        screen.insert("end", str(ras))
    elif key == "e":
        ras = round(math.e, 10)
        screen.insert("end", str(ras))
    elif key == "1/x":
        x = float(screen.get())
        if x != 0:
            ras = round(1 / x, 10)
            screen.delete(0, "end")
            screen.insert('end', str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    elif key == "eˣ":
        x = float(screen.get())
        ras = round(math.exp(x), 10)
        screen.delete(0, "end")
        screen.insert('end', str(ras))
    elif key == "x²":
        x = float(screen.get())
        ras = round(x ** 2, 10)
        screen.delete(0, "end")
        screen.insert('end', str(ras))
    elif key == 'xʸ':
        screen.insert("end", "**")
    elif key == 'x³':
        x = float(screen.get())
        ras = round(x ** 3, 10)
        screen.delete(0, "end")
        screen.insert('end', str(ras))
    elif key == '∛':
        x = float(screen.get())
        ras = round(math.cbrt(x), 10)
        screen.delete(0, "end")
        screen.insert('end', str(ras))
    elif key == '2ˣ':
        x = float(screen.get())
        ras = round(2 ** x, 10)
        screen.delete(0, "end")
        screen.insert('end', str(ras))
    elif key == 'x!':
        x = float(screen.get())
        if x < 0 or x != int(x):
            screen.delete(0, "end")
            screen.insert(0, "Error")
        else:
            ras = round(math.factorial(int(x)), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
    elif key == "sin⁻¹":
        x = float(screen.get())
        if -1 <= x <= 1:
            ras = round(math.degrees(math.asin(x)), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    elif key == "cos⁻¹":
        x = float(screen.get())
        if -1 <= x <= 1:
            ras = round(math.degrees(math.acos(x)), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    elif key == "tan⁻¹":
        x = float(screen.get())
        ras = round(math.degrees(math.atan(x)), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "sinh":
        x = float(screen.get())
        ras = round(math.sinh(x), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "cosh":
        x = float(screen.get())
        ras = round(math.cosh(x), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "tanh":
        x = float(screen.get())
        ras = round(math.tanh(x), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "sinh⁻¹":
        x = float(screen.get())
        ras = round(math.asinh(x), 10)
        screen.delete(0, "end")
        screen.insert(0, str(ras))
    elif key == "cosh⁻¹":
        x = float(screen.get())
        if x >= 1:
            ras = round(math.acosh(x), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    elif key == "tanh⁻¹":
        x = float(screen.get())
        if -1 < x < 1:
            ras = round(math.atanh(x), 10)
            screen.delete(0, "end")
            screen.insert(0, str(ras))
        else:
            screen.delete(0, "end")
            screen.insert(0, "Error")
    else:
        screen.insert("end", key)


root = ctk.CTk()
root.title("Math")
root.geometry("430x420")
root.resizable(width=False, height=False)
root.configure(fg_color="#161616")
ctk.set_appearance_mode("dark")

screen = ctk.CTkEntry(
    root,
    font=("Arial", 28),
    justify="right",
    fg_color="#0B0B0B",
    text_color="white",
    width=415,
    height=45,
)
screen.grid(row=0, column=0, columnspan=4, padx=5, pady=8, sticky="ew")

for i, key in enumerate(keys1):
    btn = ctk.CTkButton(
        root,
        text=key,
        font=("Arial", 20),
        fg_color="grey",
        text_color="white",
        border_color="grey70",
        border_width=2,
        hover_color="grey60",
        width=90,
        height=45,
        corner_radius=12,
        command=lambda k=key: press(k),
    )
    btn.grid(row=i // 4 + 1, column=i % 4, padx=5, pady=5)
    eng_buttons.append(btn)




root.mainloop()


