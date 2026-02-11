from tkinter import *
# import os
import subprocess as sd
import time 
from tkinter.ttk import Progressbar
import sys
root=Tk()
image=PhotoImage(file="images\\first_screen.png")
# height and width of the window 
height=450 
width=600
x=(root.winfo_screenwidth()//2)-(width//2)
y=(root.winfo_screenheight()//2)-(height//2)
root.geometry('{}x{}+{}+{}'.format(width,height,x,y))
root.overrideredirect(1)
root.wm_attributes('-topmost',True)
root.config(bg="#ffffff")
bg_label=Label(root,image=image,border=0)
bg_label.place(x=0,y=0)
welcome_label=Label(root,text="Welcome to Dashboard",font=("arial",20,"bold"),bg="#ffffff",fg="#000000")
welcome_label.place(x=100,y=20)
created_by=Label(root,text="Created by Divine Stanley",font=("arial",10),bg="#ffffff",fg="#000000")
created_by.place(x=170,y=50)

progress_label=Label(root,text="Loading...",font=("arial",10),bg="#ffffff",fg="#000000")
progress_label.place(x=255,y=350)

progress=Progressbar(root,orient=HORIZONTAL,length=550,mode='determinate')
progress.place(x=25,y=390)

exit_btn=Button(root,text="Exit",font=("arial",10),bg="#ff0000",fg="#ffffff",command=lambda:exit(),bd=0)
exit_btn.place(x=570,y=0)

def exit():
    root.destroy()
    sys.exit()
 
def top():
    root.withdraw()
    root.destroy()
    sd.Popen(["python", "dashboard.py"])
i=0 
def loading(): 
    global i
    if i<=100:
        if i==90:
            time.sleep(2)
        txt="please wait..."+str(i)+"%"
        progress_label.config(text=txt)
        progress_label.after(10,loading)
        progress['value']=i
        i+=1
    else:
        top()

loading()     
root.mainloop()