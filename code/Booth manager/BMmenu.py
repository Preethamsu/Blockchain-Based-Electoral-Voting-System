from tkinter import *
import tkinter.font
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import StringVar
from tkinter import messagebox
import socket
import time

class BMmenu:
    def _init_(self):
        self.root = None
        self.pincode = None
        self.uname = None

    def getbcsip(self):
        f = open("bcsip.txt","r") 
        ip=f.read()
        f.close()
        return ip
        
    def logout(self):
        self.root.destroy()
        import login as l
        l.login().login1()
            
    def votingwin(self):
        
        self.root.destroy()
        import votingclass as vc
        vc.votingclass().votingwin(self.uname, self.pincode)
        
        
    def countwin(self):
        ip = self.getbcsip()
        s = socket.socket()
        s.connect((ip,5000))
        s.send("BMCOUNT".encode())
        time.sleep(2)
        s.send(self.uname.encode())
        time.sleep(2)
        s.send(self.pincode.encode())
        time.sleep(2)
        b_count = s.recv(1024)
        #count = int.from_bytes(b_count, 'little', signed=False)
        count = int(b_count.decode())
        messagebox.showerror("showinfo", "Total Votes: "+str(count))

   
    
    def managermenu(self, uname, pincode):
        
          
        self.root=tk.Tk()
        self.root.title("Officer MENU")
        self.root.geometry('600x522')
        bg = PhotoImage(file = "bng.png")
        # Show image using label
        label2 = Label( self.root, image = bg)
        label2.place(x = 0,y = 0)
        self.uname = uname
        self.pincode=pincode
        self.root.title("BOOTH MANAGER MENU")
        
        w2 = Label(self.root, justify=RIGHT, text="BOOTH MANAGER MENU", fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=100, y=100)

        w2 = Label(self.root, justify=RIGHT, text="PINCODE :"+self.pincode, fg="red", width=30  ,height=1,font=('times', 15, 'bold'))
        w2.place(x=100, y=140)
        
        btn1 = tk.Button(self.root, text="OPEN VOTING WINDOW",width=50, command=self.votingwin)
        btn1.place(x=100, y=230)

        btn1 = tk.Button(self.root, text="COUNT TOTAL VOTES",width=50, command=self.countwin)
        btn1.place(x=100, y=270)

       
        btn3 = tk.Button(self.root, text="LOGOUT",width=50, command=self.logout)
        btn3.place(x=100, y=350)
        
   
        self.root.mainloop()

if __name__ == '__main__':
    v=BMmenu()
    pincode='560032'
    v.managermenu(pincode)
