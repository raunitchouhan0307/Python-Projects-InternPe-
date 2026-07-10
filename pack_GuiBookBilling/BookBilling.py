from tkinter import *
from reportlab.pdfgen import canvas
from datetime import datetime
class Billing:
    def __init__(self):
        self.root = Tk()
        self.root.title("Book Billing")
        self.root.geometry("450x600")
        self.root.configure(bg="lightblue")

        self.lblqty = Label(master=self.root, text="Quantity",font=("Consolas",17,"bold"))
        self.lblqty.place(x=20,y=20,width=150,height=40)
        self.entqty =Entry(master=self.root,font=("Consolas",17))
        self.entqty.place(x=190,y=20,width=150,height=40)
        self.lblprice = Label(master=self.root, text="Price",font=("Consolas",17,"bold"))
        self.lblprice.place(x=20,y=80,width=150,height=40)
        self.entprice = Entry(master=self.root,font=("Consolas",17))
        self.entprice.place(x=190,y=80,width=150,height=40)

        self.lbltotal = Label(master=self.root, text="Total",font=("Consolas",17,"bold"))
        self.lbltotal.place(x=20,y=150,width=150,height=40)
        self.enttotal = Entry(master=self.root,font=("Consolas",17))
        self.enttotal.place(x=190,y=150,width=150,height=40)
        self.lbldisper = Label(master=self.root, text="Discount %",font=("Consolas",17,"bold"))
        self.lbldisper.place(x=20,y=210,width=150,height=40)
        self.entdisper = Entry(master=self.root,font=("Consolas",17))
        self.entdisper.place(x=190,y=210,width=150,height=40)
        self.lbldisamt = Label(master=self.root, text="Discount Amt",font=("Consolas",17,"bold"))
        self.lbldisamt.place(x=20,y=270,width=150,height=40)
        self.entdisamt = Entry(master=self.root,font=("Consolas",17))
        self.entdisamt.place(x=190,y=270,width=150,height=40)
        self.lblpayamt = Label(master=self.root, text="Pay Amt",font=("Consolas",17,"bold"))
        self.lblpayamt.place(x=20,y=330,width=150,height=40)
        self.entpayamt = Entry(master=self.root,font=("Consolas",17))
        self.entpayamt.place(x=190,y=330,width=150,height=40)

        self.btnok = Button(master=self.root,text="Ok",font=("Consolas",17,"bold"),command=self.ok)
        self.btnok.place(x=20,y=400,width=110,height=40)
        self.btnclose =Button(master=self.root,text="Close",font=("Consolas",17,"bold"),command=self.close)
        self.btnclose.place(x=160,y=400,width=110,height=40)
        self.btnprint = Button(master=self.root,text="Print",font=("Consolas",17,"bold"),command=self.printbill)
        self.btnprint.place(x=300,y=400,width=110,height=40)
        self.root.mainloop()

    def ok(self):
        q = int(self.entqty.get())
        price = int(self.entprice.get())
        total = q * price
        self.enttotal.insert(0,total)

        if q>=1 and q<=10:
            d = int(5)
            self.entdisper.insert(0,d)
        elif q>=11 and q<=30:
            d = int(15)
            self.entdisper.insert(0,d)
        elif q>=30 :
            d = int(30)
            self.entdisper.insert(0,d)

        dis = int(self.entdisper.get())
        disamt = (dis/100)*total
        self.entdisamt.insert(0,disamt)

        payamount = total - disamt
        self.entpayamt.insert(0,payamount)

    def close(self):
        self.root.destroy()

    def printbill(self):
        now = datetime.now()
        current_time = now.strftime("%d-%m-%Y  %H:%M:%S")
        c = canvas.Canvas("print_output.pdf")
        c.setFont("Helvetica", 12)
        c.drawString(100, 750, "Print Report")
        c.drawString(100, 720, f"Date & Time: {current_time}")
        c.save()





