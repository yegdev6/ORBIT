tasks = []
priority_levels = ["High", "high", "Medium", "medium", "Low", "low"]


def create_task():

    while True:
        task_title = input("Enter task title: ")

        priority = input("Enter priority level: ")
        while priority not in priority_levels:
            priority = input("Invalid priority, try again: ")

        category = input("Enter category: ")

        tasks_done = input("Is that all the tasks you want to create? (y/n) ")

        task = {
            "id": len(tasks) + 1,
            "title": task_title,
            "priority": priority,
            "category": category, 
            "completed": False
            }
        tasks.append(task)

        if tasks_done == "y":
            break

def view_tasks():

    for task in tasks:
        print(f"Title: {task["title"]}")
        print(f"Priority: {task["priority"]}")
        print(f"Category: {task["category"]}")
        print(f"Completed: {task["completed"]}")
    print("-----------------------------------")




create_task()
view_tasks()
