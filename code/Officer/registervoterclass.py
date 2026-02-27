from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
from tkcalendar import DateEntry
import mysql.connector
import re 

class registervoterclass:
    
    
        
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
        
    def clearvoter(self):
        self.fname.delete(0,END)
        self.lname.delete(0,END)
        self.cal.delete(0,END)
        self.address.delete(0,END)
        self.email.delete(0,END)
        self.contact.delete(0,END)
        self.voterid.delete(0,END)
        self.varaadharid.delete(0,END)
        
  

    def registervoter(self):
        if self.varfname.get() == '':
            messagebox.showerror("showerror", "Enter First Name!")
        elif self.varlname.get() == '':
            messagebox.showerror("showerror", "Enter Last Name!")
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
        elif self.varvoterid.get() == '' :
            messagebox.showerror("showerror", "Enter Voter ID !")
        elif self.varaadharid.get() == '' :
            messagebox.showerror("showerror", " Enter your aadhar/pan card no!")
        else:
            try:
                connection = mysql.connector.connect(host='localhost', database='pythonvoting', user='root', password='root')
                cursor = connection.cursor()

                query = """select * from voter where fname = %s and voterid = %s"""

                cursor.execute(query, (self.varfname.get(),self.varvoterid.get(),))

                record = cursor.fetchall()

                if cursor.rowcount > 0:
                    messagebox.showerror("showerror", " Voter ID or aadhar/pan no. is already inserted !")
                else:
                    cursor.execute('insert into voter values(%s, %s, %s, %s, %s, %s, %s, %s, %s )', (self.varfname.get(), self.varlname.get(), self.seldate.get(), self.varaddress.get(), self.varemail.get(), self.varcontact.get(), self.varvoterid.get(), self.varaadharid.get(),'NO'))
                    connection.commit()
                    cursor.close()
                    messagebox.showinfo("showinfo", "Voter registered successfully!")
            
            except mysql.connector.Error as error:
                messagebox.showerror("showerror", "Failed to register Voter !")
                print("Failed to insert record into Laptop table {}".format(error)) 		


    def registervoterwin(self):
        self.root=tk.Tk()
        self.root.title("Voter Registration")
        self.root.geometry('600x500')
        bg = PhotoImage(file = "bng.png")
        # Show image using label
        label2 = Label( self.root, image = bg)
        label2.place(x = 0,y = 0)
        

        self.fname = None
        self.lname = None
        self.cal = None
        self.address = None
        self.email = None
        self.contact = None
        self.voterid = None
        
        self.varfname = StringVar()
        self.varlname = StringVar()
        self.seldate = StringVar()
        self.varaddress = StringVar()
        self.varemail = StringVar()
        self.varcontact = StringVar()
        self.varvoterid = StringVar()
        self.varaadharid = StringVar()
        
        
        w2 = Label(self.root, justify=RIGHT, text="VOTER REGISTRATION FORM", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=20, y=10)
        
        lb8 = Label(self.root, height=1, width=20, text="* fields are mandatory !",fg="red",font=('times', 10))
        lb8.place(x=15,y=50)
        
        lb1 = Label(self.root, height=1, width=20, text="First Name *",fg="black",font=('times', 15))
        lb1.place(x=10,y=70)
        
        self.fname = tk.Entry(self.root,textvariable= self.varfname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.fname.place(x=300, y=70)

        lb2 = Label(self.root, height=1, width=20, text="Last Name *",fg="black",font=('times', 15))
        lb2.place(x=10,y=100)
        
        self.lname = tk.Entry(self.root,textvariable=self.varlname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.lname.place(x=300, y=100)

        lb3 = Label(self.root, height=1, width=20, text="Date of Birth*",fg="black",font=('times', 15))
        lb3.place(x=10,y=130)

        self.cal=DateEntry(self.root,selectmode='day',textvariable=self.seldate)
        self.cal.place(x=300,y=130)

        lb4 = Label(self.root, height=1, width=20, text="Address",fg="black",font=('times', 15))
        lb4.place(x=10,y=160)
        
        self.address = tk.Entry(self.root,textvariable=self.varaddress,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.address.place(x=300, y=160)

        lb5 = Label(self.root, height=1, width=20, text="Email ID *",fg="black",font=('times', 15))
        lb5.place(x=10,y=190)
        
        self.email = tk.Entry(self.root,textvariable=self.varemail,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.email.place(x=300, y=190)

        lb6 = Label(self.root, height=1, width=20, text="Contact No. *",fg="black",font=('times', 15))
        lb6.place(x=10,y=220)
        
        self.contact = tk.Entry(self.root,textvariable=self.varcontact,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.contact.place(x=300, y=220)

        lb7 = Label(self.root, height=1, width=20, text="Voter ID *",fg="black",font=('times', 15))
        lb7.place(x=10,y=250)
        
        self.voterid = tk.Entry(self.root,textvariable=self.varvoterid,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.voterid.place(x=300, y=250)

        lb9 = Label(self.root, height=1, width=20, text="Aadhar/Pan Card no.*",fg="black",font=('times', 15))
        lb9.place(x=10,y=280)
        
        self.voterid = tk.Entry(self.root,textvariable=self.varaadharid,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        self.voterid.place(x=300, y=280)
       

        btn1 = tk.Button(self.root, text="Register",width=10, command=self.registervoter)
        btn1.place(x=300, y=350)

        btn2 = tk.Button(self.root, text="Clear",width=10, command=self.clearvoter)
        btn2.place(x=400, y=350)

        btn3 = tk.Button(self.root, text="Back",width=20, command=self.back1)
        btn3.place(x=300, y=420)
        
        
        self.root.mainloop()

if __name__ == '__main__':
    v=registervoterclass()
    v.registervoterwin()
