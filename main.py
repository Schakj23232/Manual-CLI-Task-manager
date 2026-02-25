import sys
import json

def check_args(required_length):
    if len(sys.argv) < required_length:
        return False
    return True

def save_tasks(data):
    with open("tasks.json", "w") as file:
        return json.dump(data, file, indent=4)


def load_tasks():
    with open("tasks.json", "r") as file:
        return json.load(file)
 

if len(sys.argv) < 2:
    print("Please provide a command (add, del, list).")
    exit()

def start_task(start_index):
    data = load_tasks()
    start_index = int(start_index)

    for task in data["tasks"]:
        if task["id"] == start_index:
            task["status"] = "Pending"
            save_tasks(data)
            break
    else:
        print("Task doesn't exist.")

def delete_task(index):
    index = int(index)
    
    data = load_tasks()

    try:

        for task in data["tasks"]:
            if task["id"] == index:
                data["tasks"].remove(task)
                break
        else:
            print("Task doesn't exist.")
            return
        
        save_tasks(data)
                




    except Exception as e:
        print(index, "doesn't exist.", type(index))

def add_task(keyword):

    try:
        data = load_tasks()
        
        if data["tasks"]:
            new_id = max(task["id"] for task in data["tasks"]) + 1
        else:
            new_id = 1

        new_task = {"id": new_id, "name": keyword, "status": "Uncompleted"}

        data["tasks"].append(new_task)
        
        save_tasks(data)
        print(f"Task ({keyword}) has been created.")


    except Exception as e:
        print("Error:", e)


def complete_task(task_id):
    task_id = int(task_id)

    data = load_tasks()

    for task in data["tasks"]:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(data)
            break
    else:
        print("Task doesn't exist.")

def edit_task(id, name):
    id = int(id)

    data = load_tasks()
    for task in data["tasks"]:
        if task["id"] == id:
            task["name"] = name
            save_tasks(data)
            break
    else:
        print("Task doesn't exist.")

def clear_task():
    data = load_tasks()
    data["tasks"].clear()
    save_tasks(data)
    print("All tasks cleared.")


def task_list():

    data = load_tasks()

    if not data["tasks"]:
        print("No tasks available.")
        return

    for task in data["tasks"]:
        print(f"[{task['id']}]  {task['name']}  |  {task['status']}")


command = sys.argv[1]

if command == "add":
    
    if not check_args(3):
        print("Please provide a task to add.")
        exit()
    else:
        add = sys.argv[2]
        add_task(add)

elif command == "complete":
    if not check_args(3):
        print("Please provide a task to complete.")
        exit()
    else:
        complete = sys.argv[2]
        complete_task(complete)

elif command == "start":
    if not check_args(3):
        print("Please provide a task to start.")
        exit()
    else:
        start = sys.argv[2]
        start_task(start)


elif command == "edit":
    if not check_args(4):
        print("Please provide a task to start.")
        exit()
    else:
        id = sys.argv[2]
        name = sys.argv[3]
        edit_task(id, name)

elif command == "clear":
    try:
        clear_task()
    except Exception as e:
        print(e)
        

elif command == "del" or command == "delete":
    if not check_args(3):
        print("Please provide a task to delete.")
        exit()
    else:
        delete = sys.argv[2]
        delete_task(delete)


elif command == "list":
    task_list()
else:
    print("Unknown command")