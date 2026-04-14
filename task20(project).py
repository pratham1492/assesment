import random

class User:
    def __init__(self, uid, name, password):
        self.data = (uid, name, password)
    def show(self):
        print(self.data)
def make_password(words):
    password = ""
    for i in range(2):
        password = password + random.choice(words)
    password = password + str(random.randint(1, 9))
    password = password + random.choice(['@', '#', '$'])
    password = password.capitalize()
    return password
try:
    uid = int(input("Enter id: "))
    name = input("Enter name: ")
    text = input("Enter words: ")
    words = text.split()
    password = make_password(words)
    if len(password) < 8:
        password = password + "123"
    user = User(uid, name, password)
    user.show()
except:
    print("Error")