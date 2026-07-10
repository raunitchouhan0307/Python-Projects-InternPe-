from tkinter import *
class Calculator():
    def __init__(self):
        self.window = Tk()
        self.window.title("Calculator")
        self.window.geometry("400x500")
        self.window.configure(background="lightgrey")
        icon = PhotoImage(file="calc.png")
        self.window.iconphoto(True, icon)

        self.ent1 = Entry(master=self.window,font=("Consolas", 17))
        self.ent1.place(x=20, y=20, width=100, height=50)
        self.ent2 = Entry(master=self.window,font=("Consolas", 17))
        self.ent2.place(x=140, y=20, width=100, height=50)
        self.ent3 = Entry(master=self.window,font=("Consolas", 17))
        self.ent3.place(x=260, y=20, width=100, height=50)

        self.btnadd =Button(master=self.window,text="+",font=("Consolas", 17),command=self.add)
        self.btnadd.place(x=40, y=90, width=80, height=40)
        self.btnsub = Button(master=self.window, text="-", font=("Consolas", 17),command=self.sub)
        self.btnsub.place(x=140, y=90, width=80, height=40)
        self.btnmul = Button(master=self.window, text="*", font=("Consolas", 17),command=self.mul)
        self.btnmul.place(x=240, y=90, width=80, height=40)

        self.btndiv = Button(master=self.window, text="/", font=("Consolas", 17),command=self.div)
        self.btndiv.place(x=40, y=150, width=80, height=40)
        self.btnmod = Button(master=self.window, text="%", font=("Consolas", 17),command=self.mod)
        self.btnmod.place(x=140, y=150, width=80, height=40)
        self.btnpower = Button(master=self.window, text="^", font=("Consolas", 17),command=self.power)
        self.btnpower.place(x=240, y=150, width=80, height=40)

        self.btnclear = Button(master=self.window, text="Clear", font=("Consolas", 17),command=self.clear)
        self.btnclear.place(x=40, y=210, width=280, height=50)
        self.window.mainloop()

    def add(self):
        num1 = int(self.ent1.get())
        num2 = int(self.ent2.get())
        answer = num1 + num2
        self.ent3.insert(0, answer)
    def sub(self):
        num1 = int(self.ent1.get())
        num2 = int(self.ent2.get())
        answer = num1 - num2
        self.ent3.insert(0, answer)
    def mul(self):
        num1 = int(self.ent1.get())
        num2 = int(self.ent2.get())
        answer = num1 * num2
        self.ent3.insert(0, answer)
    def div(self):
        num1 = int(self.ent1.get())
        num2 = int(self.ent2.get())
        answer = num1 / num2
        self.ent3.insert(0, answer)
    def mod(self):
        num1 = int(self.ent1.get())
        num2 = int(self.ent2.get())
        answer = num1 % num2
        self.ent3.insert(0, answer)
    def power(self):
        num1 = int(self.ent1.get())
        num2 = int(self.ent2.get())
        answer = num1 ** num2
        self.ent3.insert(0, answer)
    def clear(self):
        self.ent1.delete(0, "end")
        self.ent2.delete(0, "end")
        self.ent3.delete(0, "end")