tasks = []

def add():
    tasks.append(input("Enter task: "))

def view():
    if tasks:
        print(tasks)
    else:
        print("No tasks.")

while True:
    try:
        choice = int(input("1.Add 2.View 3.Exit: "))

        if choice == 1:
            add()
        elif choice == 2:
            view()
        elif choice == 3:
            break
        else:
            print("Invalid choice")
    except:
        print("Enter a number")