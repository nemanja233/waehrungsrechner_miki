from tkinter import *

class CurrencyConverter(Frame):

    def __init__(self, window=None):
        super().__init__(window)
        self.pack()

        self.rate = {"EUR": 1, "RSD": 117, "JPY": 160}

        self.__create_widgets()

    def __create_widgets(self):
        self.lbl_menge = Label(self, text="Betrag:", width=20, padx=10, pady=10)
        self.lbl_menge.grid(row=0, column=0)

        self.eingabe = Entry(self, width=20)
        self.eingabe.grid(row=0, column=1)

        self.lbl_von = Label(self, text="Von:", padx=10, pady=10)
        self.lbl_von.grid(row=1, column=0)

        self.von_var = StringVar(value="EUR")
        self.menue_von = OptionMenu(self, self.von_var, *self.rate.keys())
        self.menue_von.grid(row=1, column=1)

        self.lbl_nach = Label(self, text="Nach:", padx=10, pady=10)
        self.lbl_nach.grid(row=2, column=0)

        self.nach_var = StringVar(value="RSD")
        self.menue_nach = OptionMenu(self, self.nach_var, *self.rate.keys())
        self.menue_nach.grid(row=2, column=1)

        self.btn = Button(self, text="Umrechnen", command=self.__convert, width=20, padx=10, pady=10)
        self.btn.grid(row=3, column=1)

        self.ausgabe = Label(self, text="Ergebnis:", width=30, padx=10, pady=10)
        self.ausgabe.grid(row=4, column=1)

    def __convert(self):
            wert = float(self.eingabe.get())
            von = self.von_var.get()
            nach = self.nach_var.get()

            in_euro = wert / self.rate[von]
            ergebnis = in_euro * self.rate[nach]

            self.ausgabe.config(text=f"Ergebnis: {ergebnis:.2f}")


if __name__ == "__main__":
    root = Tk()
    root.title("Währungsrechner")
    app = CurrencyConverter(window=root)
    app.mainloop()