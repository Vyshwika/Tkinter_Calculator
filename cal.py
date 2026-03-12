import tkinter as tk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("360x420")

        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        entry = tk.Entry(
            frame,
            font=("Arial", 18),
            textvariable=self.input_text,
            justify="right",
            width=24
        )
        entry.pack()

    def create_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),

            ('sin', 5, 0), ('cos', 5, 1), ('√', 5, 2), ('x²', 5, 3)
        ]

        for text, row, col in buttons:
            if text == "=":
                btn = tk.Button(frame, text=text, width=6, height=2,
                                command=self.calculate)
            elif text in ('sin', 'cos', '√', 'x²'):
                btn = tk.Button(frame, text=text, width=6, height=2,
                                command=lambda t=text: self.special(t))
            else:
                btn = tk.Button(frame, text=text, width=6, height=2,
                                command=lambda t=text: self.press(t))

            btn.grid(row=row, column=col, padx=2, pady=2)

        tk.Button(
            frame, text="Clear", width=26, height=2,
            command=self.clear
        ).grid(row=6, column=0, columnspan=4, pady=5)

    def press(self, value):
        self.expression += value
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.expression = result
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def special(self, func):
        try:
            value = float(self.expression)

            if func == "sin":
                result = math.sin(value)
            elif func == "cos":
                result = math.cos(value)
            elif func == "√":
                result = math.sqrt(value)
            elif func == "x²":
                result = value ** 2

            self.expression = str(result)
            self.input_text.set(self.expression)

        except:
            self.input_text.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.input_text.set("")


root = tk.Tk()
Calculator(root)
root.mainloop()

