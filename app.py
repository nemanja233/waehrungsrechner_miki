from tkinter import *
#HALLLOOOOOOOOOOOOOOOO
class Rechner(Frame):

    def __init__(self, window=None):
        super().__init__(window)
        self.pack()

        self.rate = {"EUR": 1, "RSD": 117, "JPY": 160}

        self.language = "DE"

        self.translations = {
            "DE": {
                "amount": "Betrag:",
                "from": "Von:",
                "to": "Nach:",
                "convert": "Umrechnen",
                "result": "Ergebnis:",
                "switch": "Sprache wechseln"},
            
            "EN": {
                "amount": "Amount:",
                "from": "From:",
                "to": "To:",
                "convert": "Convert",
                "result": "Result:",
                "switch": "Switch Language"}
        }

        self.__create_widgets()
        self.__update_language()

    def __create_widgets(self):

        self.lbl_menge = Label(self, width=20, padx=10, pady=10)
        self.lbl_menge.grid(row=0, column=0)

        self.eingabe = Entry(self, width=20)
        self.eingabe.grid(row=0, column=1)

        self.lbl_von = Label(self, padx=10, pady=10)
        self.lbl_von.grid(row=1, column=0)

        self.von_var = StringVar(value="EUR")
        self.menue_von = OptionMenu(self, self.von_var, *self.rate.keys())
        self.menue_von.grid(row=1, column=1)

        self.lbl_nach = Label(self, padx=10, pady=10)
        self.lbl_nach.grid(row=2, column=0)

        self.nach_var = StringVar(value="RSD")
        self.menue_nach = OptionMenu(self, self.nach_var, *self.rate.keys())
        self.menue_nach.grid(row=2, column=1)

        self.btn = Button(self, command=self.__convert, width=20, padx=10, pady=10)
        self.btn.grid(row=3, column=1)

        self.lang_btn = Button(self, command=self.__switch_language)
        self.lang_btn.grid(row=3, column=0)

        self.ausgabe = Label(self, width=30, padx=10, pady=10)
        self.ausgabe.grid(row=4, column=1)

    def __switch_language(self):
        self.language = "EN" if self.language == "DE" else "DE"
        self.__update_language()

    def __update_language(self):
        t = self.translations[self.language]
        self.lbl_menge.config(text=t["amount"])
        self.lbl_von.config(text=t["from"])
        self.lbl_nach.config(text=t["to"])
        self.btn.config(text=t["convert"])
        self.lang_btn.config(text=t["switch"])
        self.ausgabe.config(text=t["result"])

    def __convert(self):
        try:
            wert = float(self.eingabe.get())
            von = self.von_var.get()
            nach = self.nach_var.get()

            in_euro = wert / self.rate[von]
            ergebnis = in_euro * self.rate[nach]

            t = self.translations[self.language]
            self.ausgabe.config(text=f"{t['result']} {ergebnis:.2f} {nach}")

        except:
            self.ausgabe.config(text="Error")


if __name__ == "__main__":
    root = Tk()
    root.title("Currency Converter")
    app = Rechner(window=root)
    app.mainloop()