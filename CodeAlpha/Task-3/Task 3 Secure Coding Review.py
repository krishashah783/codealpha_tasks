import sqlite3

def cs():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user (
        username TEXT,
        password TEXT
    )
    """)
    while True:
        a=input("1.Regestration 2.login 3.Exit:")
    
        if a == "1":
            print("Registration")
            reg_user = input("Enter username: ")
            reg_pass = input("Enter password: ")

            cursor.execute("INSERT INTO user VALUES (?, ?)", (reg_user, reg_pass))
            conn.commit()
            print("Registration successful!\n")
        
        elif a == "2":
            attempt=3
            while attempt>0:
                print("Login")
                login_user = input("Enter username: ")
                login_pass = input("Enter password: ")

                cursor.execute(
                    "SELECT * FROM user WHERE username=? AND password=?",
                    (login_user, login_pass)
                )

                data = cursor.fetchone()
            
                
                if data:
                    print("Login successful!")
                    break
                else:
                    attempt-=1
                    print("Invalid credentials")
                    print("Attempt left :",attempt)
            if attempt==0:
                print("Account locked")
                break
        
        else:
            break
                    

    conn.close()

cs()