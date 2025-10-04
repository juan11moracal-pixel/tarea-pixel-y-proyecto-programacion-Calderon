import tkinter as tk

# Matriz de colores para un hongo de Mario (13x13)
hongo = [
    ["", "", "", "", "red", "red", "red", "red", "red", "", "", "", ""],
    ["", "", "", "red", "red", "red", "red", "red", "red", "red", "", "", ""],
    ["", "", "red", "red", "red", "red", "red", "red", "red", "red", "red", "", ""],
    ["", "red", "red", "red", "red", "red", "red", "red", "red", "red", "red", "red", ""],
    ["red", "red", "white", "red", "red", "red", "red", "red", "red", "red", "white", "red", "red"],
    ["red", "white", "white", "white", "red", "red", "red", "red", "red", "white", "white", "white", "red"],
    ["red", "white", "white", "white", "red", "red", "red", "red", "red", "white", "white", "white", "red"],
    ["red", "red", "white", "red", "red", "red", "red", "red", "red", "red", "white", "red", "red"],
    ["", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", ""],
    ["", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", ""],
    ["", "", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "", ""],
    ["", "", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "", ""],
    ["", "", "", "brown", "brown", "brown", "brown", "brown", "brown", "brown", "", "", ""],
]

root = tk.Tk()
root.title("Pixel Art Hongo Grande")

for y, fila in enumerate(hongo):
    for x, color in enumerate(fila):
        if color:
            lbl = tk.Label(root, bg=color, width=2, height=1, borderwidth=1, relief="solid")
        else:
            lbl = tk.Label(root, bg="white", width=2, height=1, borderwidth=1, relief="solid")
        lbl.grid(row=y, column=x)

root.mainloop()