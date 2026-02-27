from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
from tkinter import simpledialog
import socket
import time
import mysql.connector

class menu:
    def _init_(self):
        self.root = None
        
    def logout(self):
        self.root.destroy()
        import login as l
        l.login().login1()
            
    def registervoterwin(self):
        self.root.destroy()
        import registervoterclass as rvc
        rvc.registervoterclass().registervoterwin()
        
    def registercandidatewin(self):
        self.root.destroy()
        import registercandidateclass as rcc
        rcc.registercandidateclass().registercandidatewin()

    def registerbmanagerwin(self):
        self.root.destroy()
        import registerboothmanagerclass as rbmc
        rbmc.registerboothmanagerclass().registerboothmanagerwin()

    def closetoplevel(self):
        self.another_screen.destroy()

    def displayresult(self,pincode,count,dict1):
        self.another_screen = Toplevel()
        self.another_screen.title("ELECTION RESULTS")

        self.w2 = Label(self.another_screen, justify=RIGHT, text="ELECTION RESULTS FOR PINCODE "+pincode, fg="red", width=60  ,height=1,font=('times', 15, 'bold'))
        self.w2.place(x=20, y=10)

        self.tree = ttk.Treeview(self.another_screen, column=("c1", "c2"), show='headings')
        self.tree["columns"] = ("CANDIDATE NAME", "PARTY", "TOTAL VOTES")
        
        self.tree.column("CANDIDATE NAME", anchor=tk.CENTER)

        self.tree.heading("CANDIDATE NAME", text="CANDIDATE NAME")

        self.tree.column("PARTY", anchor=tk.CENTER)

        self.tree.heading("PARTY", text="PARTY")

        self.tree.column("TOTAL VOTES", anchor=tk.CENTER)

        self.tree.heading("TOTAL VOTES", text="TOTAL VOTES")


        self.tree.place(x=10, y=70, height =200)
     
        try:
            from dbconnection import dbconnection
            obj = dbconnection()
            connection = obj.dbconnect()
            cursor = connection.cursor()

            query = """select * from candidate where pincode = %s"""
            cursor.execute(query, (pincode,))
            record = cursor.fetchall()

            if cursor.rowcount > 0:
                totalrows = len(record)
                totalcols = 2

                for i in range(totalrows):
                    row = []
                    row.append(record[i][0]+" "+record[i][1])
                    row.append(record[i][7])
                    if record[i][7] in dict1.keys():
                        row.append(dict1[record[i][7]])
                    else:
                        row.append("0")
                        
                    self.tree.insert("", tk.END, values=row) 
                connection.close()           
            else:
                messagebox.showerror("showerror", "There are no candidates for voting!")
        except mysql.connector.Error as error:
            messagebox.showerror("showerror", "Failed to Login !")
            print("Failed to login {}".format(error))

        w3 = Label(self.another_screen, justify=RIGHT, text="TOTAL VOTES: "+str(count), fg="blue", width=30  ,height=1,font=('times', 15, 'bold'))
        w3.place(x=20, y=300)
        
        b=Button(self.another_screen,text="CLOSE",command=self.closetoplevel)
        b.place(x=20, y=330)

        self.another_screen.geometry('700x400')
        self.another_screen.mainloop()
        

    def countvoteswin(self):
        pincode = simpledialog.askstring(title="Counting", prompt="Enter Pincode:")
        f = open("bcsip.txt","r") 
        ip=f.read()
        f.close()
        s = socket.socket()
        s.connect((ip,5000))
        s.send("OFFICERCOUNT".encode())
        time.sleep(2)
        s.send(pincode.encode())
        #time.sleep(2)
        b_count = s.recv(1024)
        #count = int.from_bytes(b_count, 'little', signed=False)
        scount=b_count.decode()
        print('scount: ',scount)
        print(type(scount))
       
        count=int(scount)
        #messagebox.showinfo("showinfo", "Total Votes: "+str(count))
        
        votes1 = ''
        if count != 0:
            votes = s.recv(1024)
            votes1=votes.decode()

            votelist=votes1.split('@')
            print(votelist)

            dict1 ={}
            for v in votelist:
                if v != '':
                    r=v.split('$')
                    print(r)
                    dict1[r[0]]=r[1]
                
            self.displayresult(pincode,count,dict1)    
            
        else:    
            messagebox.showinfo("showinfo", "Total Votes: "+str(count))
          
            
    
    def officermenu(self):
        
          
        self.root=tk.Tk()
        self.root.title("Officer MENU")
        self.root.geometry('600x522')
        bg = PhotoImage(file = "bng.png")
        # Show image using label
        label2 = Label( self.root, image = bg)
        label2.place(x = 0,y = 0)
        w2 = Label(self.root, justify=RIGHT, text="OFFICER MENU", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=100, y=150)
        
        btn1 = tk.Button(self.root, text="REGISTER VOTER",width=50, command=self.registervoterwin)
        btn1.place(x=100, y=230)

        btn1 = tk.Button(self.root, text="REGISTER CANDIDATE",width=50, command=self.registercandidatewin)
        btn1.place(x=100, y=270)

        btn2 = tk.Button(self.root, text="REGISTER BOOTH MANAGER",width=50, command=self.registerbmanagerwin)
        btn2.place(x=100, y=310)

        btn2 = tk.Button(self.root, text="COUNT VOTES",width=50, command=self.countvoteswin)
        btn2.place(x=100, y=350)

        btn3 = tk.Button(self.root, text="LOGOUT",width=50, command=self.logout)
        btn3.place(x=100, y=390)
        
       
        self.root.mainloop()

