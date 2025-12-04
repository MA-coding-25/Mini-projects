def start():
    print("Options: \n 1. Log in \n 2. Register")
    choice = input("What do you want to do? ")
    if choice.lower() == "log in":
        authenticate_user()
    else:
        add_user()

def authenticate_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    details = username + "," + password
    details_file = open("songs.txt", "r")
    details_list = details_file.readlines()
    if details in details_list:
        
    else:
        print("Incorrect username or password. You are not an authorised player. \n Returning to home screen...")
        start()

start()