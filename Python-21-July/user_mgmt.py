class User:
    def __init__(self, name, email, username, password):
        self.name = name
        self.email = email
        self.username = username
        self.password = password

    def __user_registration__(self):
        self.name = input("Enter your name: ")
        self.email = input("Enter your email: ")
        self.username = input("Enter your username: ")
        self.password = input("Enter your password: ")

class Admin(User):
    super().__init__()
    

class Guest(User):
    super().__init__()

class Registered(User):
    super().__init__()