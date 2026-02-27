# 🗳️ Blockchain-Based Electoral Voting System

**Author:** Preetham Siddapura Umesh 
**Email:** preetham.umesh2003@gmail.com  
**LinkedIn:** [https://www.linkedin.com/in/preethamsu/]

A **Blockchain-Based Electronic Voting System** implemented in **Python and MySQL**, designed to provide **secure, transparent, and tamper-proof digital voting**.  

This project demonstrates the application of blockchain concepts in election systems and is developed for **academic and educational purposes**.

A **Blockchain-Based Electronic Voting System** implemented using **Python and MySQL**, designed to provide **secure, transparent, and tamper-proof digital voting**.  
This project is developed for **academic and educational purposes** and demonstrates the application of blockchain concepts in election systems.

---

## 📌 Features

- Secure vote storage using blockchain
- Immutable and transparent voting records
- Role-based access:
  - Election Officer
  - Booth Manager
  - Blockchain Server
- Voter, candidate, and booth manager registration
- Encrypted data handling
- MySQL database integration

---

## 🛠️ Technologies Used

- **Python 3**
- **MySQL**
- **Blockchain concepts**
- **Cryptography**
- **Tkinter (GUI)**
- **Git & GitHub**

---

## 📁 Project Structure


blockchain-voting/
│
├── code/
│ ├── Blockchain server/
│ │ ├── block.py
│ │ ├── blockchain.py
│ │ ├── main.py
│ │ └── secret.key
│ │
│ ├── Officer/
│ │ ├── login.py
│ │ ├── menu.py
│ │ ├── registervoterclass.py
│ │ ├── registercandidateclass.py
│ │ ├── registerboothmanagerclass.py
│ │ └── dbconnection.py
│ │
│ ├── Booth manager/
│ │ ├── login.py
│ │ ├── BMmenu.py
│ │ ├── votingclass.py
│ │ └── dbconnection.py
│
├── db/
│ └── pythonvoting.sql
│
├── requirements.txt
├── secret.key
└── README.md


---

## ⚙️ Prerequisites

Ensure the following are installed on your system:

- macOS (Apple Silicon / M2 supported)
- Python **3.9+**
- MySQL Server
- Git
- VS Code (recommended)

Check versions:
```bash
python3 --version
mysql --version
git --version
🔧 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/Preethamsu/Blockchain-Based-Electoral-Voting-System.git
cd Blockchain-Based-Electoral-Voting-System
2️⃣ Create Virtual Environment (Recommended)
python3 -m venv venv
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt

If required:

pip install flask cryptography pymysql pillow
🗄️ Database Setup (MySQL)
1️⃣ Create Database
CREATE DATABASE pythonvoting;
USE pythonvoting;
2️⃣ Import Database Schema
mysql -u root -p pythonvoting < db/pythonvoting.sql
3️⃣ Configure Database Connection

Edit all dbconnection.py files and update credentials:

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="your_mysql_password",
    database="pythonvoting"
)
🚀 Running the Application (Important Order)
🔹 Step 1: Start Blockchain Server
cd "code/Blockchain server"
python3 main.py

⚠️ Keep this terminal running

🔹 Step 2: Run Election Officer Module

Open a new terminal:

cd "code/Officer"
python3 login.py

Election Officer responsibilities:

Register voters

Register candidates

Register booth managers

🔹 Step 3: Run Booth Manager Module

Open another terminal:

cd "code/Booth manager"
python3 login.py

Booth Manager responsibilities:

Authenticate voters

Cast votes

Submit votes to blockchain

🔐 Security Notes

secret.key is used for encryption

Do not use real election data

Blockchain ensures immutability of votes

🐞 Common Issues
MySQL Connection Error

Ensure MySQL server is running

Verify database credentials

Confirm database exists

GUI Not Opening (macOS)
brew install python-tk

📌 macOS Notes (Apple Silicon)

Use python3 instead of python

Ignore .bat files (Windows-only)

.pyc and __pycache__ can be ignored

📜 License

This project is intended for academic use only.
