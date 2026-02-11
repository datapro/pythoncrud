
from tkinter import * 
import tkinter.messagebox as message
import database
import sqlite3
# con=sqlite3.connect(database.inventory.db)
def showMessaage():
    message.showinfo("Prompt","User register successfully")
def reg():
    # pass  
    fullname=ent1.get()
    email=ent2.get()
    contact=ent3.get()
    address=ent4.get()
    remark=ent5.get("1.0", "end-1c")
    password=ent6.get()

    if fullname=="" or email=="" or contact=="" or address=="" or remark=="" or password=="":
        message.showinfo("Promt","Empty record not allowed, please fill the form")
        return
    database.con
    database.cur
    try:
        database.cur.execute('''insert into users(fullname,email,contact,address,remark,password)
                    values(?,?,?,?,?,?)''',(fullname,email,contact,address,remark,password))
        database.con.commit()
        message.showinfo("Prompt","Registration Successfully made")
        ent1.delete(0,"end")
        ent2.delete(0,"end")
        ent3.delete(0,"end")
        ent4.delete(0,"end")
        ent6.delete("1.0", "end-1c")
        ent6.delete(0,"end")

    except:

        message.showinfo("Prompt","Record already")


rt=Tk()
rt.geometry("450x600+400+0")
rt.title("Registration Page")
rt.resizable(0,0)
lbl1=Label(rt, text="Registration Area", font=("sanserif",20,"bold"),foreground="#000", underline=5)
lbl1.grid(row=0, column=1)

lbl2=Label(rt,text="Full Name:", font=("sanserif",10,"bold"), fg="black")
lbl2.grid(row=1,column=0, pady=10)

ent1=Entry(rt, width=50, relief="flat")
ent1.grid(row=1, column=1)

lbl3=Label(rt,text="Email:", font=("sanserif",10,"bold"), fg="black")
lbl3.grid(row=2,column=0,pady=10)

ent2=Entry(rt, width=50, relief="flat")
ent2.grid(row=2, column=1)

lbl4=Label(rt,text="Address:", font=("sanserif",10,"bold"), fg="black")
lbl4.grid(row=3,column=0,pady=10)

ent3=Entry(rt, width=50, relief="flat")
ent3.grid(row=3, column=1)


lbl5=Label(rt,text="Contact:", font=("sanserif",10,"bold"), fg="black")
lbl5.grid(row=4,column=0,pady=10)

ent4=Entry(rt, width=50, relief="flat")
ent4.grid(row=4, column=1)

lbl6=Label(rt,text="Remark:", font=("sanserif",10,"bold"), fg="black")
lbl6.grid(row=5,column=0,pady=10)

ent5=Text(rt, width=40,height=10, relief="flat")
ent5.grid(row=5, column=1)

lbl7=Label(rt,text="Password:", font=("sanserif",10,"bold"), fg="black")
lbl7.grid(row=6,column=0,pady=10)

ent6=Entry(rt, width=50, relief="flat", show="*")
ent6.grid(row=6, column=1)


btn=Button(rt,text="Submit", font=("sanserif",10,"bold"), bg="#000",fg="#fff", relief="flat", width=20,
           command=reg)
btn.grid(row=7,column=1, pady=10)

stockFrame=Frame(rt)
stock=Label(stockFrame,text="success", fg="#00f")
stock.pack()
stockFrame.grid(row=8, column=1)

rt.mainloop()