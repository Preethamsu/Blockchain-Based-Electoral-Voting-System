from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
 

class login:
 
    def _init_(self):
        self.root = None
       
    def login1(self):
    
        def submit():
            if (varUname.get()=='officer' and passwd.get()=='officer'):
                messagebox.showinfo("showinfo", "Valid User!")
                self.root.destroy()
                from menu import menu
                obj=menu()
                obj.officermenu()
            else:
                messagebox.showerror("showerror", "Invalid username/password!")

        def clear():
            uname.delete(0,END)
            pwd.delete(0,END)

        def exit1():
            print('in exit')
            self.root.destroy()
    
        self.root = tk.Tk()

        self.root.geometry('600x522')
        bg = PhotoImage(file = "vote.png")
        # Show image using label
        label2 = Label( self.root, image = bg)
        label2.place(x = 0,y = 0)
        
        varUname =StringVar()
        passwd = StringVar()
        
        w2 = Label(self.root, justify=RIGHT, text="OFFICER LOGIN FORM", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=20, y=10)
        
        lb1 = Label(self.root, height=1, width=20, text="User Name",fg="black",font=('times', 15))
        lb1.place(x=10,y=70)
       
        uname = tk.Entry(self.root,textvariable=varUname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        uname.place(x=300, y=70)

        lb2 = Label(self.root, height=1, width=20, text="Password",fg="black",font=('times', 15))
        lb2.place(x=10,y=100)
       
        pwd = tk.Entry(self.root,show="*", textvariable=passwd,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        pwd.place(x=300, y=100)

        btn1 = tk.Button(self.root, text="Submit",width=10, command=submit)
        btn1.place(x=150, y=180)

        btn2 = tk.Button(self.root, text="Forget password?",width=20, command=clear)
        btn2.place(x=250, y=180)

        btn2 = tk.Button(self.root, text="Clear",width=10, command=clear)
        btn2.place(x=430, y=180)

        btn3 = tk.Button(self.root, text="Exit",width=20, command=exit1)
        btn3.place(x=300, y=240)
        
       
        self.root.mainloop()

if __name__ == "__main__":
    l=login()
    l.login1()
