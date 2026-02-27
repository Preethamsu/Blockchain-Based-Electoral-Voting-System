from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
import mysql.connector

class login:
 
    def _init_(self):
        self.root = None
       
    def login1(self):
    
        def submit():
             if self.varUname.get() == '':
                messagebox.showerror("showerror", "Enter User Name!")
             elif self.passwd.get() == '':
                messagebox.showerror("showerror", "Enter Password!")
             else:
                try:
                    from dbconnection import dbconnection
                    obj = dbconnection()
                    connection = obj.dbconnect()
                    cursor = connection.cursor()

                    query = """select * from boothmanager where uname = %s and pass = %s"""

                    cursor.execute(query, (self.varUname.get(),self.passwd.get(),))

                    record = cursor.fetchall()

                    if cursor.rowcount > 0:
                        messagebox.showinfo("showinfo", "Successfull login !")
                        pincode = record[0][5]
                        messagebox.showinfo("showinfo", "Pincode is "+pincode)
                        
                        self.root.destroy()
                        from BMmenu import BMmenu
                        obj=BMmenu()
                        obj.managermenu(self.varUname.get(),pincode)
                        
                    else:
                        messagebox.showerror("showerror", "Invalid username/password!")    
                    
                except mysql.connector.Error as error:
                    messagebox.showerror("showerror", "Failed to Login !")
                    print("Failed to login {}".format(error))     

                
           

        def clear():
            uname.delete(0,END)
            pwd.delete(0,END)

        def exit1():
            print('in exit')
            self.root.destroy()
            
        '''def mailreceiver(self,msg,sender,receiver,pswd):
        port = 465  # For SSL
        smtp_server = "smtp.gmail.com"
        sender_email = sender  # Enter your address
        receiver_email = receiver  # Enter receiver address
        password = pswd
        message = """\
        Subject: VOTING EMAIL

        """ 

        message+=msg

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(smtp_server, port, context=context) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message)
            print('email sent successfully')

        def forgetpassword():
            query = """select * from boothmanager where email = %s"""
            cursor.execute(query, (self.varemail.get(),,))
            record = cursor.fetchall()'''
    
        self.root = tk.Tk()
        self.root.geometry('600x522')
        bg = PhotoImage(file = "vote.png")
        # Show image using label
        label2 = Label( self.root, image = bg)
        label2.place(x = 0,y = 0)
        
        self.varUname =StringVar()
        self.passwd = StringVar()
        
        w2 = Label(self.root, justify=RIGHT, text="BOOTH MANAGER LOGIN FORM", fg="red", width=40  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=20, y=10)
        
        lb1 = Label(self.root, height=1, width=20, text="User Name",fg="black",font=('times', 15))
        lb1.place(x=10,y=70)
       
        uname = tk.Entry(self.root,textvariable=self.varUname,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        uname.place(x=300, y=70)

        lb2 = Label(self.root, height=1, width=20, text="Password",fg="black",font=('times', 15))
        lb2.place(x=10,y=100)
       
        pwd = tk.Entry(self.root,show="*", textvariable=self.passwd,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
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
