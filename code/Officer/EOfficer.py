from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
from tkcalendar import DateEntry
import mysql.connector
import re

           
def loginwindow():
    global root
    root=tk.Tk()
    root.title("Officer Login")

    global varUname 
    global passwd

    global uname
    global pwd

    varUname =StringVar()
    passwd = StringVar()
        
    w2 = Label(root, justify=RIGHT, text="OFFICER LOGIN FORM", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
    w2.place(x=20, y=10)
        
    lb1 = Label(root, height=1, width=20, text="User Name",fg="black", bg="cyan",font=('times', 15))
    lb1.place(x=10,y=70)
       
    uname = tk.Entry(root,textvariable=varUname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    uname.place(x=300, y=70)

    lb2 = Label(root, height=1, width=20, text="Password",fg="black", bg="cyan",font=('times', 15))
    lb2.place(x=10,y=100)
       
    pwd = tk.Entry(root,show="*", textvariable=passwd,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    pwd.place(x=300, y=100)

    btn1 = tk.Button(root, text="Submit",width=10, command=submit)
    btn1.place(x=300, y=140)

    btn2 = tk.Button(root, text="Clear",width=10, command=clear)
    btn2.place(x=400, y=140)

    btn3 = tk.Button(root, text="Exit",width=20, command=exit1)
    btn3.place(x=300, y=180)
        
    root.geometry('600x400')
    root.mainloop()

    
def submit():
    if (varUname.get()=='officer' and passwd.get()=='officer'):
        messagebox.showinfo("showinfo", "Valid User!")
        root.destroy()
        menu()
    else:
        messagebox.showerror("showerror", "Invalid username/password!")

def clear():
    uname.delete(0,END)
    pwd.delete(0,END)

def exit1():
    print('in exit')
    root.destroy()


def menu():
       
    global root1
    root1=tk.Tk()
    root1.title("Officer MENU")

    
        
    w2 = Label(root1, justify=RIGHT, text="OFFICER MENU", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
    w2.place(x=20, y=10)
        
   
    btn1 = tk.Button(root1, text="REGISTER VOTER",width=50, command=registervoterwin)
    btn1.place(x=10, y=70)

    btn1 = tk.Button(root1, text="REGISTER CANDIDATE",width=50, command=registercandidatewin)
    btn1.place(x=10, y=110)

    btn2 = tk.Button(root1, text="REGISTER BOOTH MANAGER",width=50, command=registerbmanagerwin)
    btn2.place(x=10, y=150)

    btn2 = tk.Button(root1, text="COUNT VOTES",width=50, command=countvoteswin)
    btn2.place(x=10, y=190)

    btn3 = tk.Button(root1, text="LOGOUT",width=50, command=logout)
    btn3.place(x=10, y=230)
        
    root1.geometry('500x400')
    root1.mainloop()



def registerbmanagerwin():
    pass

def countvoteswin():
    pass

def solveemail(s):
   pat = "^[a-zA-Z0-9-_]+@[a-zA-Z0-9]+\.[a-z]{1,3}$"
   if re.match(pat,s):
      return True
   return False
    
def registervoterwin():
    root1.destroy()
    def registervoter():
     if varfname.get() == '':
         messagebox.showerror("showerror", "Enter First Name!")
     elif varlname.get() == '':
         messagebox.showerror("showerror", "Enter Last Name!")
     elif seldate.get() == '':
         messagebox.showerror("showerror", "Select DOB!")
     elif varaddress.get() == '':
         messagebox.showerror("showerror", "Enter Address!")
     elif varemail.get() == '':
         messagebox.showerror("showerror", "Enter Email ID!")
     elif solveemail(varemail.get()) == False:
         messagebox.showerror("showerror", "Enter proper Email ID!")
     elif varcontact.get() == '':
         messagebox.showerror("showerror", "Enter Contact No.!")
     elif len(varcontact.get()) != 10 :
         messagebox.showerror("showerror", " Contact No. should be 10 digit!")    
     elif (varcontact.get()).isdecimal() == False :
         messagebox.showerror("showerror", " Contact No. should be only digits!")
     elif varvoterid.get() == '' :
         messagebox.showerror("showerror", "Enter Voter ID !")
     else:
         try:
            connection = mysql.connector.connect(host='localhost', database='pythonvoting', user='root', password='root')
            cursor = connection.cursor()
            cursor.execute('insert into voter values(%s, %s, %s, %s, %s, %s, %s )', (varfname.get(), varlname.get(), seldate.get(), varaddress.get(), varemail.get(), varcontact.get(), varvoterid.get()))
            connection.commit()
            cursor.close()
            messagebox.showinfo("showinfo", "Voter registered successfully!")
            
         except mysql.connector.Error as error:
             messagebox.showerror("showerror", "Failed to register Voter !")
             print("Failed to insert record into Laptop table {}".format(error)) 

    def clearvoter():
        fname.delete(0,END)
        lname.delete(0,END)
        cal.delete(0,END)
        address.delete(0,END)
        email.delete(0,END)
        contact.delete(0,END)
        voterid.delete(0,END)

    def back1():
        root.destroy()
        menu()


    
    
    #root1.destroy()
    global root
    root=tk.Tk()
    root.title("Voter Registration")

    global varfname 
    global varlname
    global seldate
    global varaddress
    global varemail
    global varcontact
    global varvoterid
    

    global fname
    global lname
    global cal
    global address
    global email
    global contact
    global voterid

    varfname =StringVar()
    varlname = StringVar()
    seldate = StringVar()
    varaddress = StringVar()
    varemail = StringVar()
    varcontact = StringVar()
    varvoterid = StringVar()
        
    w2 = Label(root, justify=RIGHT, text="VOTER REGISTRATION FORM", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
    w2.place(x=20, y=10)
        
    lb1 = Label(root, height=1, width=20, text="First Name",fg="black", bg="cyan",font=('times', 15))
    lb1.place(x=10,y=70)
        
    fname = tk.Entry(root,textvariable=varfname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    fname.place(x=300, y=70)

    lb2 = Label(root, height=1, width=20, text="Last Name",fg="black", bg="cyan",font=('times', 15))
    lb2.place(x=10,y=100)
        
    lname = tk.Entry(root,textvariable=varlname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    lname.place(x=300, y=100)

    lb3 = Label(root, height=1, width=20, text="Date of Birth",fg="black", bg="cyan",font=('times', 15))
    lb3.place(x=10,y=130)

    cal=DateEntry(root,selectmode='day',textvariable=seldate)
    cal.place(x=300,y=130)

    lb4 = Label(root, height=1, width=20, text="Address",fg="black", bg="cyan",font=('times', 15))
    lb4.place(x=10,y=160)
        
    address = tk.Entry(root,textvariable=varaddress,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    address.place(x=300, y=160)

    lb5 = Label(root, height=1, width=20, text="Email ID",fg="black", bg="cyan",font=('times', 15))
    lb5.place(x=10,y=190)
        
    email = tk.Entry(root,textvariable=varemail,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    email.place(x=300, y=190)

    lb6 = Label(root, height=1, width=20, text="Contact No.",fg="black", bg="cyan",font=('times', 15))
    lb6.place(x=10,y=220)
        
    contact = tk.Entry(root,textvariable=varcontact,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    contact.place(x=300, y=220)

    lb7 = Label(root, height=1, width=20, text="Voter ID",fg="black", bg="cyan",font=('times', 15))
    lb7.place(x=10,y=250)
        
    voterid = tk.Entry(root,textvariable=varvoterid,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    voterid.place(x=300, y=250)

    btn1 = tk.Button(root, text="Register",width=10, command=registervoter)
    btn1.place(x=300, y=290)

    btn2 = tk.Button(root, text="Clear",width=10, command=clearvoter)
    btn2.place(x=400, y=290)

    btn3 = tk.Button(root, text="Back",width=20, command=back1)
    btn3.place(x=300, y=330)
        
    root.geometry('600x400')
    root.mainloop()


def registercandidatewin():
    #root1.destroy()
    def registercandidate():
     if varfname.get() == '':
         messagebox.showerror("showerror", "Enter First Name!")
     elif varlname.get() == '':
         messagebox.showerror("showerror", "Enter Last Name!")
     elif seldate.get() == '':
         messagebox.showerror("showerror", "Select DOB!")
     elif varaddress.get() == '':
         messagebox.showerror("showerror", "Enter Address!")
     elif varemail.get() == '':
         messagebox.showerror("showerror", "Enter Email ID!")
     elif solveemail(varemail.get()) == False:
         messagebox.showerror("showerror", "Enter proper Email ID!")
     elif varcontact.get() == '':
         messagebox.showerror("showerror", "Enter Contact No.!")
     elif len(varcontact.get()) != 10 :
         messagebox.showerror("showerror", " Contact No. should be 10 digit!")    
     elif (varcontact.get()).isdecimal() == False :
         messagebox.showerror("showerror", " Contact No. should be only digits!")
     elif varvoterid.get() == '' :
         messagebox.showerror("showerror", "Enter Voter ID !")
     else:
         try:
            connection = mysql.connector.connect(host='localhost', database='pythonvoting', user='root', password='root')
            cursor = connection.cursor()
            cursor.execute('insert into candidate values(%s, %s, %s, %s, %s, %s, %s )', (varfname.get(), varlname.get(), seldate.get(), varaddress.get(), varemail.get(), varcontact.get(), varvoterid.get()))
            connection.commit()
            cursor.close()
            messagebox.showinfo("showinfo", "Candidate registered successfully!")
            
         except mysql.connector.Error as error:
             messagebox.showerror("showerror", "Failed to register Candidate !")
             print("Failed to insert record into Laptop table {}".format(error)) 

    def clearcandidate():
        fname.delete(0,END)
        lname.delete(0,END)
        cal.delete(0,END)
        address.delete(0,END)
        email.delete(0,END)
        contact.delete(0,END)
        voterid.delete(0,END)

    def back1():
        root.destroy()
        menu()


    
    
    #root1.destroy()
    #root
    root=tk.Tk()
    root.title("Candidate Registration")

    '''
    varfname 
    varlname
    seldate
    varaddress
    varemail
    varcontact
    varpincode
    varparty
    

    fname
    lname
    cal
    address
    email
    contact
    pincode
    party
    '''
    varfname =StringVar()
    varlname = StringVar()
    seldate = StringVar()
    varaddress = StringVar()
    varemail = StringVar()
    varcontact = StringVar()
    varpincode = StringVar()
    varparty = StringVar()
        
    w2 = Label(root, justify=RIGHT, text="CANDIDATE REGISTRATION FORM", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
    w2.place(x=20, y=10)
        
    lb1 = Label(root, height=1, width=20, text="First Name",fg="black", bg="cyan",font=('times', 15))
    lb1.place(x=10,y=70)
        
    fname = tk.Entry(root,textvariable=varfname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    fname.place(x=300, y=70)

    lb2 = Label(root, height=1, width=20, text="Last Name",fg="black", bg="cyan",font=('times', 15))
    lb2.place(x=10,y=100)
        
    lname = tk.Entry(root,textvariable=varlname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    lname.place(x=300, y=100)

    lb3 = Label(root, height=1, width=20, text="Date of Birth",fg="black", bg="cyan",font=('times', 15))
    lb3.place(x=10,y=130)

    cal=DateEntry(root,selectmode='day',textvariable=seldate)
    cal.place(x=300,y=130)

    lb4 = Label(root, height=1, width=20, text="Address",fg="black", bg="cyan",font=('times', 15))
    lb4.place(x=10,y=160)
        
    address = tk.Entry(root,textvariable=varaddress,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    address.place(x=300, y=160)

    lb5 = Label(root, height=1, width=20, text="Email ID",fg="black", bg="cyan",font=('times', 15))
    lb5.place(x=10,y=190)
        
    email = tk.Entry(root,textvariable=varemail,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    email.place(x=300, y=190)

    lb6 = Label(root, height=1, width=20, text="Contact No.",fg="black", bg="cyan",font=('times', 15))
    lb6.place(x=10,y=220)
        
    contact = tk.Entry(root,textvariable=varcontact,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    contact.place(x=300, y=220)

    lb7 = Label(root, height=1, width=20, text="Pincode",fg="black", bg="cyan",font=('times', 15))
    lb7.place(x=10,y=250)
        
    pincode = tk.Entry(root,textvariable=varpincode,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
    pincode.place(x=300, y=250)

    lb8 = Label(root, height=1, width=20, text="Party",fg="black", bg="cyan",font=('times', 15))
    lb8.place(x=10,y=280)

    options_list=['BJP','CONGRESS','JDS','INDEPENDENT']   
    #party = tk.OptionMenu(root, varparty,'BJP','CONGRESS','JDS','INDEPENDENT',width=40)
    party=ttk.Combobox(root, textvariable=varparty)
    
    party.place(x=300, y=280)

    btn1 = tk.Button(root, text="Register",width=10, command=registercandidate)
    btn1.place(x=300, y=320)

    btn2 = tk.Button(root, text="Clear",width=10, command=clearcandidate)
    btn2.place(x=400, y=320)

    btn3 = tk.Button(root, text="Back",width=20, command=back1)
    btn3.place(x=300, y=360)
        
    root.geometry('600x400')
    root.mainloop()



def logout():
    root1.destroy()
    loginwindow()
       
#loginwindow()
registercandidatewin()
#registervoterwin()
