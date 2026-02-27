from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
from tkcalendar import DateEntry
import mysql.connector
import smtplib, ssl
from tkinter import simpledialog
from tkinter.messagebox import askyesno
import random
from cryptography.fernet import Fernet
import socket
import time

class votingclass:
    def _init_(self):
        self.root = None
        self.pincode = None
        
    def back(self):
        self.root.destroy()
        from BMmenu import BMmenu
        obj=BMmenu()
        obj.managermenu(self.uname,self.pincode)
            
    def mailreceiver(self,msg,sender,receiver,pswd):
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

    def encrypt(self,party):
        key=open("secret.key", "rb").read()
        encoded_message = party.encode()
        f = Fernet(key)
        encrypted_message = f.encrypt(encoded_message)
        return encrypted_message

    def savevoteinblockchain(self,party):
        enc=self.encrypt(party)
        f = open("bcsip.txt","r") 
        ip=f.read()
        f.close()
        s = socket.socket()
        s.connect((ip, 5000))
        s.send('INSERTBLOCK'.encode())
        time.sleep(2)
        s.send(self.uname.encode())
        time.sleep(2)
        s.send(self.pincode.encode())
        time.sleep(2)
        s.send(enc)
        time.sleep(2)
        reply = s.recv(1024)
        if reply.decode() == 'SUCCESS':
            messagebox.showinfo("Info", "Vote Added in Blockchain!")
       
        
    def votenow(self):
        if self.selcandidate == '':
            messagebox.showerror("showerror", "Select party to vote!")
            return
        elif self.varvid.get() == '':
            messagebox.showerror("showerror", "Enter voterID!")
            return
            
        try:
            from dbconnection import dbconnection
            obj = dbconnection()
            connection = obj.dbconnect()
            cursor = connection.cursor()

            query = """select emailid from voter where voterid = %s and dob = %s and voted = %s"""
            cursor.execute(query, (self.varvid.get(), self.vardob.get(), 'NO',))
            record = cursor.fetchall()

            if cursor.rowcount > 0:
                self.vemail = record[0][0]
                msg = 'You have selected '+self.selcandidate+'('+self.selparty+')Are you sure that you want to vote?'
                answer = askyesno(title='confirmation', message=msg)

                otp = random.randint(1000,9999)
                if answer:
                    msg='OTP for voter id '+self.varvid.get()+' is '+str(otp)
                    self.mailreceiver(msg,'sukrutha3112@gmail.com',self.vemail,'oxevsttkpjzgogdr')

                    attempt = 0
                    while attempt < 3:
                        USER_INP = simpledialog.askstring(title="OTP INPUT", prompt="Enter OTP:")

                        if USER_INP == str(otp):
                            self.savevoteinblockchain(self.selparty)
                            cursor.execute('update voter set voted = %s where voterid = %s', ('YES', self.varvid.get() ))
                            connection.commit()
                            cursor.close()
                            messagebox.showinfo("showinfo", "Voting successfull ")
                            break
                        else:
                           messagebox.showerror("showerror", "Invalid OTP Entered!try Again!")
                           attempt=attempt+1

                    if attempt == 3:
                        messagebox.showerror("showerror", "Maximum attempts reached, voting cancelled!")
                else:
                   messagebox.showinfo("showinfo", "Voting cancelled!")
                   
                
            else:
                messagebox.showerror("showerror", "You Cannot Vote !\nDetails dont match or Voting is already done!")

                
            connection.close()           
            
        except mysql.connector.Error as error:
            messagebox.showerror("showerror", "Failed to Login !")
            print("Failed to login {}".format(error))


    def selectItem(self, a):
        print('in selectitem')
        curItem = self.tree.focus()
        print(self.tree.item(curItem).keys())
        d1 = self.tree.item(curItem)
        print(d1['values'])
        l = d1['values']
        self.selcandidate = l[0]
        self.selparty = l[1]
    
    def votingwin(self, uname, pincode):
        
          
        self.root=tk.Tk()
        self.uname = uname
        self.pincode=pincode
        self.varvid =StringVar()
        self.vardob = StringVar()
        self.selcandidate = ''
        self.selparty = ''
        
        self.root.title("VOTING WINDOW")
        
        w2 = Label(self.root, justify=RIGHT, text="VOTING WINDOW", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=20, y=10)

        w3 = Label(self.root, justify=RIGHT, text="PINCODE :"+self.pincode, fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w3.place(x=20, y=40)

        self.tree = ttk.Treeview(self.root, column=("c1", "c2"), show='headings')
        self.tree["columns"] = ("CANDIDATE NAME", "PARTY")
        
        self.tree.column("CANDIDATE NAME", anchor=tk.CENTER)

        self.tree.heading("CANDIDATE NAME", text="CANDIDATE NAME")

        self.tree.column("PARTY", anchor=tk.CENTER)

        self.tree.heading("PARTY", text="PARTY")


        self.tree.place(x=10, y=70, height =200)
        self.tree.bind('<ButtonRelease-1>', self.selectItem)


        try:
            from dbconnection import dbconnection
            obj = dbconnection()
            connection = obj.dbconnect()
            cursor = connection.cursor()

            query = """select * from candidate where pincode = %s"""
            cursor.execute(query, (self.pincode,))
            record = cursor.fetchall()

            if cursor.rowcount > 0:
                totalrows = len(record)
                totalcols = 2

                for i in range(totalrows):
                    row = []
                    row.append(record[i][0]+" "+record[i][1])
                    row.append(record[i][7])
                    self.tree.insert("", tk.END, values=row) 
                connection.close()           
            else:
                messagebox.showerror("showerror", "There are no candidates for voting!")
        except mysql.connector.Error as error:
            messagebox.showerror("showerror", "Failed to Login !")
            print("Failed to login {}".format(error))

        w4 = Label(self.root, justify=RIGHT, text="Enter Voter ID:", fg="blue", width=20  ,height=1,font=('times', 12, 'bold'))
        w4.place(x=0, y=300)

        vid = tk.Entry(self.root,textvariable=self.varvid,width=20,fg='black',bg='white' ,font=('times', 15, ' bold '))
        vid.place(x=200, y=300)

        w5 = Label(self.root, justify=RIGHT, text="Select DOB:", fg="blue", width=20  ,height=1,font=('times', 12, 'bold'))
        w5.place(x=0, y=330)

        vdob = DateEntry(self.root,selectmode='day',textvariable=self.vardob)
        vdob.place(x=200, y=330)
        
        
        btn1 = tk.Button(self.root, text="VOTE NOW",width=50, command=self.votenow)
        btn1.place(x=200, y=360, width=100)
        
        '''
        btn1 = tk.Button(self.root, text="COUNT TOTAL VOTES",width=50, command=self.countwin)
        btn1.place(x=10, y=110)

        '''
        btn3 = tk.Button(self.root, text="BACK",width=50, command=self.back)
        btn3.place(x=10, y=400)
        
        self.root.geometry('500x450')
        self.root.mainloop()

if __name__ == '__main__':
    v=votingclass()
    pincode='560032'
    v.votingwin('xyz', pincode)
