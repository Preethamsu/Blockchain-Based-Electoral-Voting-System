from blockchain import Blockchain
import socket
from cryptography.fernet import Fernet
import time

def decrypt(party):
        key=open("secret.key", "rb").read()
        encoded_message = party.encode()
        f = Fernet(key)
        decmsg = f.decrypt(encoded_message)
        return decmsg

def main():

    
    print()
    blockchain = Blockchain()
    print(blockchain.chain)
    print()

    host = 'localhost'
    port = 5000
    s = socket.socket()
    s.bind((host, port))

    s.listen(5)
    while True:
        print('waiting for request..')
        c, addr = s.accept()
        print('accepted..')
        msg = c.recv(1024)
        print(msg.decode()+"\n")

        if msg.decode() == 'INSERTBLOCK':
            bmid = c.recv(1024)
            pincode = c.recv(1024)
            party = c.recv(1024)
            data1 = {'bmid': bmid.decode().format(5),'pincode': pincode.decode().format(5),'party': party.decode().format(5),}
        
            blockchain.add_new_data(data1)
            newindex=blockchain.mine()
            print(newindex)

            c.send(b"SUCCESS")
            
        elif msg.decode() == 'BMCOUNT':
            bmid = c.recv(1024)
            pincode = c.recv(1024)
            count = 0
            print("chain len: ",len(blockchain.chain))
            if len(blockchain.chain) > 1:
               for i,b in enumerate(blockchain.chain):
                   if i>0:
                       keys=b.data[0]
                       print(keys['bmid'])
                       if keys['bmid'] == bmid.decode() and keys['pincode'] == pincode.decode():
                           count=count+1
        
                
            print(count)
            #b_count = count.to_bytes(2, 'little', signed=False)
            c.send(str(count).encode())

        elif msg.decode() == 'OFFICERCOUNT':
            pincode = c.recv(1024)
            count1 = 0
            votes=[]
            print("chain len: ",len(blockchain.chain))
           
            if len(blockchain.chain) > 1:
               for i,b in enumerate(blockchain.chain):
                   if i>0:
                       keys=b.data[0]
                       print(keys['bmid'])
                       if keys['pincode'] == pincode.decode():
                           count1=count1+1
                           print('count1: ',type(count1))
                           v=decrypt(keys['party'])
                           votes.append(v.decode())

            print(votes)
            Unique_votes = set(votes)
            unique_list = (list(Unique_votes))
            print(unique_list)
            counts=''
            for i in unique_list:
                c1=votes.count(i)
                counts=counts+i+'$'+str(c1)+'@'
            
           
            print(type(counts))    
            print(counts)
            #b_count = count.to_bytes(5, 'little', signed=False)
            print(str(count1))
            count2=str(count1)
            
            print(type(count2))
            print(count2)
            c.send(str(count1).encode())
            if count1 != 0:
                c.send(counts.encode())
            
        c.close()
    

if __name__ == "__main__":
    main()
