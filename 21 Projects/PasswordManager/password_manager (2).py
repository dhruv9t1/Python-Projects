from cryptography.fernet import Fernet

def write_key():
    key = Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key)
write_key()

def load_key():
    with open("key.key","rb") as key_file:
        return key_file.read()

key = load_key() 
fer = Fernet(key)
def view():
    with open("PasswordManager/password.txt","r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user,pwd = data.split("|")
            print(f"User : {user} \nPassword : {fer.decrypt(pwd.encode()).decode()}")
def add():
    name = input("Account Name : ")
    pwd = input("Enter the Password")
    with open("PasswordManager/password.txt","a") as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

 

while True:
    mode = input("Would you like to add a new password or view existing ones . (View/Add) or q to quit : ").lower()
    if mode =="q":
        break
    elif mode == "view": 
        view()
    elif mode == "add":
        add()
    else:
        print("InValid Mode")
        continue