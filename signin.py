# pip install tk 
# import
# set master 
# load the window 

# import tkinter 
# divine=tkinter.Tk()

# divine.mainloop()
# import tkinter 
# top=tkinter.Tk()
# top.title("Login Page")
# top.geometry("500x200+400+100")
# top.config(background="#ffccdd")
# top.resizable(0,0)
# lbl=tkinter.Label(top,text="Login Area",font=("sanserif", 20,"bold"), bg="#ffccdd",fg="#000")
# lbl.pack()

# lbl1=tkinter.Label(top,text="Email: ",font="sanserif, 10", bg="#ffccdd",fg="#000")
# lbl1.pack(side="top")
# ent=tkinter.Entry(top,width=50, relief="flat")
# ent.pack()

# lbl2=tkinter.Label(top,text="Password: ",font="sanserif, 10", bg="#ffccdd",fg="#000")
# lbl2.pack()
# ent1=tkinter.Entry(top,width=50, relief="flat", show="*")
# ent1.pack()

# btn=tkinter.Button(top,text="Sign in" ,bg="black",fg="white", width=20,)
# btn.pack(pady=10)
# top.mainloop()

# method2
# import tkinter as ajoke
# master=ajoke.Tk()
# master.geometry("600x400+400+100")
# lbl=ajoke.Label(master,text="Login Area",font="sanserif, 20", fg="#000")
# lbl.pack()

# lbl1=ajoke.Label(master,text="Email: ",font="sanserif, 10", fg="#000")
# lbl1.pack(side="top")
# ent=ajoke.Entry(master,width=50, relief="flat")
# ent.pack()

# lbl2=ajoke.Label(master,text="Password: ",font="sanserif, 10", fg="#000")
# lbl2.pack()
# ent1=ajoke.Entry(master,width=50, relief="flat", show="*")
# ent1.pack()

# btn=ajoke.Button(master,text="Sign in" ,bg="black",fg="white", width=20,)
# btn.pack(pady=10)
# master.mainloop()


from tkinter import *
import tkinter.messagebox as message
import database as db
import subprocess as sd
r=Tk()
r.geometry("300x200+500+200")
r.resizable(False,False)
r.title("Login Page")
lbl=Label(r,text="Login Area",font="sanserif, 20", fg="#000")
lbl.pack()
def signup():
    r.destroy()
    sd.run(["python", "loading.py"])

def login():
    username=ent.get()
    password=ent1.get()
    if username=="" and password=="":
        message.showinfo("Prompt","Please enter username and password")
    elif username=="ur" or password=="":
        message.showinfo("Prompt","unAuthorized access")
        return 
    db.con 
    db.cur.execute("select * from users where email=? and password=?", (username, password))
    row=db.cur.fetchone()
    if row:
        message.showinfo("Prompt","Login Successful")
        signup()
        
    else:
        message.showinfo("Prompt","Invalid username and password")
    

       

lbl1=Label(r,text="Email: ",font="sanserif, 10", fg="#000")
lbl1.pack(side="top")
ent=Entry(r,width=50, relief="flat")
ent.pack()

lbl2=Label(r,text="Password: ",font="sanserif, 10", fg="#000")
lbl2.pack()
ent1=Entry(r,width=50, relief="flat", show="*")
ent1.pack()

btn=Button(r,text="Sign in" ,bg="black",fg="white", width=20, command=login)
btn.pack(pady=10)
r.mainloop()