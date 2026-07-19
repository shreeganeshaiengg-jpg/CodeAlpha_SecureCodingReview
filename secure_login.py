import hashlib

USERNAME = "admin"

PASSWORD_HASH = hashlib.sha256("12345".encode()).hexdigest()

username = input("Enter Username: ")
password = input("Enter Password: ")

password_hash = hashlib.sha256(password.encode()).hexdigest()

if username == USERNAME and password_hash == PASSWORD_HASH:
    print("Login Successful")
else:
    print("Invalid Username or Password")