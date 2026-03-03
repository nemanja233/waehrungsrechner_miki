import tkinter as tk

def convert():
    try:
        amount = float(entry.get())
        currency = variable.get()

        if currency == "Yen":
            result = amount * 160
        elif currency == "Kronen":
            result = amount * 11
        else:
            result = amount

        label_result.config(text=f"Ergebnis: {result:.2f}")
    except:
        label_result.config(text="Ungültige Eingabe")

root = tk.Tk()
root.title("Währungsrechner")

entry = tk.Entry(root)
entry.pack()

variable = tk.StringVar(root)
variable.set("Yen")

option = tk.OptionMenu(root, variable, "Yen", "Kronen")
option.pack()

button = tk.Button(root, text="Umrechnen", command=convert)
button.pack()

label_result = tk.Label(root, text="Ergebnis:")
label_result.pack()

root.mainloop()