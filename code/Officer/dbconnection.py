import mysql.connector

class dbconnection:

    def dbconnect(self):
        connection = mysql.connector.connect(host='localhost', database='pythonvoting', user='root', password='root')
        return connection

    
