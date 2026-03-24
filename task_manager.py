================= IMPORTS ================
from datetime import datetime

================= LOGIN FUNCTION =================
def login(): username = input("Enter username: ") password = input("Enter password: ")

with open("user.txt", "r") as file:
    for line in file:
        user, pwd = line.strip().split(", ")
        if username == user and password == pwd:
            print("Login successsful!")
            return username

print("Invalid login details")
exit()
================= REGISTER USER =================
def reg_user(): new_user = input("New username: ")

with open("user.txt", "r") as file:
    for line in file:
        user, _ = line.strip().split(", ")
        if new_user == user:
            print("Username already exists!")
            return

 new_pass = input("New password: ")
 confirm = input("Confirm password: ")

 if new_pass == confirm: 
     with open("user.txt", "a") as file:
         file.write("f"\n{new_user}, {new_pass}")
     print("User registered successfully!")
 else:
     print("Passwords do not match!")
================= ADD TASK =================
def add_task(): user = input("Assign to: ") title = input("Task title: ") desc = input("Description: ") due = input("Due date (YYYY-MM-DD): ")

assigned = datetime.today().strftime("%Y-%m-%d")

with open("tasks.txt", "a") as file:
    file.write(f"\n{user}, {title}, {desc}, {assigned}, {due}, No")

print("Task added!")
================= VIEW ALL TASKS =================
def view_all(): with open(tasks.txt", "r") as file: for i, ;line in enumerate(ile, start=1): user, title, desc, assigned, due, completed = line.strip().split(", ")

              print(f"""
Task {i} Assigned to: {user} Title: {title} Description: {desc} Assigned: {assigned} Due: {due} Completed: {completed} """)

================= VIEW MY TASKS =================
def view_mine(username): with open(tasks.txt", "r") as file: for i, ;line in enumerate(ile, start=1): user, title, desc, assigned, due, completed = line.strip().split(", ")

          if user == username:
            print(f"""
Task {i} Assigned to: {user} Title: {title} Description: {desc} Assigned: {assigned} Due: {due} Completed: {completed} """)

================= VIEW COMPLETED TASKS =================
def view_completed(): with open(tasks.txt", "r") as file: for line in file: if "Yes" in line: print(line)

================= DELETE TASK =================
def delete_task(): with open("tasks.txt", "r") as file: tasks = file.readlines()

for i, task in enumerate(tasks, start=1):
    print(f"{i}. {task.strip()}")

try:
    num = int(input("Enter task number to delete: "))
    if 1 <= num <= len(tasks):
        tasks.pop(num - 1)

        with open("tasks.txt", "w") as file:
            for task in tasks:
                file.write(task)

        print("Task deleted successfully!")
    else:
        print("Invalid number")
expect: print("Invalid input")

================= MAIN PROGRAM =================
username = login()

while True:

# ===== MENU =====
if username == "admin":
    print("""
Please select one of the following options: r - register user a - add task va - view all tasks vm - view my tasks del - delete task e - exit """) else: print(""" Please select one of the following options: a - add task va - view all tasks vm - view my tasks vc - view completed tasks del - delete task e - exit """)

choice = input("Select option: ").lower()

# ===== OPTIONS =====
if choice == "r" and username == "admin":
    reg_user()

elif choice == "a":
    add_task()

elif choice == "va":
    view_all()

elif choice == "vm":
    view_mine(username)

elif choice == "vc" and username == "admin":
    view_completed()

elif choice == "del" and username == "admin":
    delete_task()

elif choice == "e":
    print("Goodbye!")
    break

else:
    print("Invalid option, try again.")