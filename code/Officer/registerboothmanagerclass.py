from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
from tkcalendar import DateEntry
import mysql.connector
import re

class registerboothmanagerclass:
    
    
        
    def _init_(self):
        self.root = None
        
        
        
        
        print('in const')
        
        
    def solveemail(self,s):
        pat = "^[a-zA-Z0-9-_]+@[a-zA-Z0-9]+\.[a-z]{1,3}$"
        if re.match(pat,s):
           return True
        return False    
        
        
    def back1(self):
        self.root.destroy()
        from menu import menu
        obj=menu()
        obj.officermenu()
        
    def clearboothmanager(self):
        self.name.delete(0,END)
        self.cal.delete(0,END)
        self.address.delete(0,END)
        self.email.delete(0,END)
        self.contact.delete(0,END)
        self.pincode.delete(0,END)
        self.uname.delete(0,END)
        self.pass1.delete(0,END)

    def registerboothmanager(self):
        if self.varname.get() == '':
            messagebox.showerror("showerror", "Enter Full Name!")
        elif self.seldate.get() == '':
            messagebox.showerror("showerror", "Select DOB!")
        elif self.varaddress.get() == '':
            messagebox.showerror("showerror", "Enter Address!")
        elif self.varemail.get() == '':
            messagebox.showerror("showerror", "Enter Email ID!")
        elif self.solveemail(self.varemail.get()) == False:
            messagebox.showerror("showerror", "Enter proper Email ID!")
        elif self.varcontact.get() == '':
            messagebox.showerror("showerror", "Enter Contact No.!")
        elif len(self.varcontact.get()) != 10 :
            messagebox.showerror("showerror", " Contact No. should be 10 digit!")    
        elif (self.varcontact.get()).isdecimal() == False :
            messagebox.showerror("showerror", " Contact No. should be only digits!")
        elif self.varpincode.get() == '' :
            messagebox.showerror("showerror", "Enter pincode !")
        elif len(self.varpincode.get()) != 6 :
            messagebox.showerror("showerror", " Pincode should be 6 digit!")    
        elif (self.varpincode.get()).isdecimal() == False :
            messagebox.showerror("showerror", " pincode should be only digits!")
        elif self.varuname.get() == '' :
            messagebox.showerror("showerror", " Enter user Name!")
        elif self.varpass.get() == '' :
            messagebox.showerror("showerror", " Enter Password!")
        elif self.varaadharid.get() == '' :
            messagebox.showerror("showerror", " Enter your aadhar/pan card no!")
        else:
            try:
                from dbconnection import dbconnection
                obj = dbconnection()
                connection = obj.dbconnect()
                cursor = connection.cursor()

                query = """select * from boothmanager where uname = %s"""

                cursor.execute(query, (self.varname.get(),))

                record = cursor.fetchall()

                if cursor.rowcount > 0:
                    messagebox.showerror("showerror", "Username is already registered !")
                else:
                    cursor.execute('insert into boothmanager values(%s, %s, %s, %s, %s, %s, %s, %s, %d )', (self.varname.get(), self.seldate.get(), self.varaddress.get(), self.varemail.get(), self.varcontact.get(), self.varpincode.get(), self.varuname.get(), self.varpass.get(), self.varaadharid.get()))
                    connection.commit()
                    cursor.close()
                    messagebox.showinfo("showinfo", "Booth Manager registered successfully!")
            
            except mysql.connector.Error as error:
                messagebox.showerror("showerror", "Failed to register booth manager !")
                print("Failed to insert record into boothmanager table {}".format(error)) 		


    def registerboothmanagerwin(self):
        self.root=tk.Tk()
        self.root.title("Booth Manager Registration")
        self.root.geometry('600x500')
        bg = PhotoImage(file = "bng.png")
        # Show image using label
        label2 = Label( self.root, image = bg)
        label2.place(x = 0,y = 0)
        

        self.name = None
        self.cal = None
        self.address = None
        self.email = None
        self.contact = None
        self.pincode = None
        self.uname = None
        self.pass1 = None
        
        self.varname =StringVar()
        self.seldate = StringVar()
        self.varaddress = StringVar()
        self.varemail = StringVar()
        self.varcontact = StringVar()
        self.varpincode = StringVar()
        self.varuname = StringVar()
        self.varpass = StringVar()
        self.varaadharid = StringVar()
        
        w2 = Label(self.root, justify=RIGHT, text="BOOTH MANAGER REGISTRATION FORM", fg="red", width=40  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=20, y=10)
        lb11 = Label(self.root, height=1, width=20, text="* fields are mandatory !",fg="red",font=('times', 10))
        lb11.place(x=15,y=50)
        lb1 = Label(self.root, height=1, width=20, text="Full Name*",fg="black",font=('times', 15))
        lb1.place(x=10,y=70)
        
        self.name = tk.Entry(self.root,textvariable=self.varname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.name.place(x=300, y=70)

        lb3 = Label(self.root, height=1, width=20, text="Date of Birth",fg="black",font=('times', 15))
        lb3.place(x=10,y=100)

        self.cal=DateEntry(self.root,selectmode='day',textvariable=self.seldate)
        self.cal.place(x=300,y=100)

        lb4 = Label(self.root, height=1, width=20, text="Address*",fg="black",font=('times', 15))
        lb4.place(x=10,y=130)
        
        self.address = tk.Entry(self.root,textvariable=self.varaddress,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.address.place(x=300, y=130)

        lb5 = Label(self.root, height=1, width=20, text="Email ID*",fg="black",font=('times', 15))
        lb5.place(x=10,y=160)
        
        self.email = tk.Entry(self.root,textvariable=self.varemail,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.email.place(x=300, y=160)

        lb6 = Label(self.root, height=1, width=20, text="Contact No.*",fg="black",font=('times', 15))
        lb6.place(x=10,y=190)
        
        self.contact = tk.Entry(self.root,textvariable=self.varcontact,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.contact.place(x=300, y=190)

        lb7 = Label(self.root, height=1, width=20, text="Pincode*",fg="black",font=('times', 15))
        lb7.place(x=10,y=220)
        
        self.pincode = tk.Entry(self.root,textvariable=self.varpincode,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.pincode.place(x=300, y=220)

        lb8 = Label(self.root, height=1, width=20, text="User Name*",fg="black",font=('times', 15))
        lb8.place(x=10,y=250)

        self.uname = tk.Entry(self.root,textvariable=self.varuname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.uname.place(x=300, y=250)
        
        lb9 = Label(self.root, height=1, width=20, text="Password*",fg="black",font=('times', 15))
        lb9.place(x=10,y=280)

        self.pass1 = tk.Entry(self.root,textvariable=self.varpass,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.pass1.place(x=300, y=280)
        lb10 = Label(self.root, height=1, width=20, text="Aadhar/Pan Card no.*",fg="black",font=('times', 15))
        lb10.place(x=10,y=310)
        
        self.voterid = tk.Entry(self.root,textvariable=self.varaadharid,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.voterid.place(x=300, y=310)

        btn1 = tk.Button(self.root, text="Register",width=10, command=self.registerboothmanager)
        btn1.place(x=300, y=350)

        btn2 = tk.Button(self.root, text="Clear",width=10, command=self.clearboothmanager)
        btn2.place(x=400, y=350)

        btn3 = tk.Button(self.root, text="Back",width=20, command=self.back1)
        btn3.place(x=300, y=420)
        
        self.root.mainloop()

if __name__ == '__main__':
    v=registerboothmanagerclass()
    v.registerboothmanagerwin()
