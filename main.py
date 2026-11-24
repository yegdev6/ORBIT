import sqlite3
con = sqlite3.connect("main.db")
cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS task(id INTEGER PRIMARY KEY, title TEXT NOT NULL, priority TEXT NOT NULL DEFAULT 'No Priority', category TEXT NOT NULL DEFAULT 'No Category', completed BOOLEAN NOT NULL DEFAULT 0 CHECK(completed in (0, 1)), deletion BOOLEAN NOT NULL DEFAULT 0 CHECK(deletion in (0, 1)))")
con.commit()


tasks = []
priority_levels = ["High", "high", "Medium", "medium", "Low", "low"]
next_id = 1

def increase_id():
    global next_id
    next_id += 1


def create_task():

    while True:
        task_title = input("Enter task title: ").strip()

        if not task_title:
            print("Task cannot be empty or just spaces ")
            continue


        priority = input("Enter priority level: ")
        while priority not in priority_levels:
            priority = input("Invalid priority, try again: ")

        category = input("Enter category: ")

        tasks_done = input("Is that all the tasks you want to create? (y/n) ")

        task = {
            "id": next_id,
            "title": task_title,
            "priority": priority,
            "category": category, 
            "completed": False
            }
        tasks.append(task)
        increase_id()

        cur.execute("""
            INSERT INTO task (title, priority, category)
            VALUES (?, ?, ?)
        """, (task_title, priority, category))

        con.commit()
        

        if tasks_done == "y":
            break


def view_tasks():

    for task in tasks:
        print(f"ID: {task["id"]}")
        print(f"Title: {task["title"]}")
        print(f"Priority: {task["priority"]}")
        print(f"Category: {task["category"]}")
        print(f"Completed: {task["completed"]}")
    print("-----------------------------------")


def complete_task():
    try:
        request_id = int(input("What is the ID number of the task you want to complete? "))
    except ValueError:
        print("Please enter a valid ID number ")    
        return

    for task in tasks:
        if task["id"] == request_id:

            user_response = input("Is your task completed? (y/n) ")

            if user_response == "y":
                task["completed"] = True
                break

            elif user_response == "n":
                task["completed"] = False
                print("This task is not complete ")
                break
            else:
                print("Not a valid response ")
                break
    else:
        print("Not a valid ID Number ")


def delete_task():
    try:
        delete_request = int(input("What is the ID number of the task you want to delete? "))
    except ValueError:
        print("Please enter a valid ID number ")    
        return

    for task in tasks:
        if task["id"] == delete_request:
            user_ask = input(f"Would you like to delete {task["title"]}? (y/n) ")

            if user_ask == "y":
                tasks.remove(task)
                print(f"{task["title"]} has been deleted ")
                break

            elif user_ask == "n":
                return

            else:
                print("Not a valid response ")
                break
    else:
        print("Not a valid ID number ")


def main_menu():
    while True:
        print("============ PROJECT ORBIT ============")
        print("1. Create task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Exit ORBIT")
        print("=======================================")

        try:
            user_selection = int(input("Select an option: "))
        except ValueError:
            print("That is not a valid option")
            continue


        if user_selection == 1:
            create_task()
        elif user_selection == 2:
            view_tasks()
            input("Press Enter to return to the menu ")
        elif user_selection == 3:
            complete_task()
        elif user_selection == 4:
            delete_task()
        elif user_selection == 5:
            break
        else:
            print("Not a valid option")


main_menu()

        