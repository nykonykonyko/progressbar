from tkinter import *
from tkinter.ttk import *
screen = Tk()
screen.geometry("700x700")
#screen.config(background="red",border=10,borderwidth=10,relief="raised")
screen.title("Money")
menubar = Menu(screen)
file = Menu(menubar,tearoff=0)
menubar.add_cascade(label="File", menu=file)
file.add_command(label="NewFile",command=None)
file.add_command(label="NewFolder",command=None)
file.add_command(label="OpenFile",command=None)
file.add_command(label="Save",command=None)
file.add_separator()
file.add_command(label="Exit",command=screen.destroy)
edit = Menu(menubar,tearoff=0)
menubar.add_cascade(label="Edit", menu=edit)
edit.add_command(label="Undo",command=None)
edit.add_command(label="Redo",command=None)
edit.add_separator()
edit.add_command(label="Cut",command=None)
edit.add_command(label="Copy",command=None)
edit.add_command(label="Paste",command=None)

def abc():
    a = t.get(1.0,END)
    b = e.get()
    c = box.get()
    Label(screen,text=a+b+c).pack()
    progress["value"]+=1
    screen.after(100,abc)
Label(screen,text="As solitary as an oyster",font="Arial 25 bold").pack(pady=20,side="left",anchor="nw")
t = Text(screen,width=100,height=4)
t.pack()
e = Entry(screen,width=100,font="Arial 25 bold")
e.pack(pady=20)

box = Spinbox(screen,from_=0,to=10,state="readonly")
box.pack(pady=20)
progress = Progressbar(screen,orient=HORIZONTAL,length=200,mode="indeterminate")
progress.pack(pady=20)
Button(screen,text="Submit",width=30,command=abc).pack(pady=20,side="right",anchor="ne")



screen.config(menu=menubar)
screen.mainloop()