import json
def save_tasks():
    with open("tasks.json","w") as file:
        json.dump(tasks,file,indent=4)
def load_tasks():
    try:
        with open("tasks.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

tasks = load_tasks()
def add_task():
    save_tasks()
    task = input("Enter new task:")
    tasks.append({
        "task":task,
        "done":False,

    })
    print("Task added successfully!")
   
def view_tasks():
    if len(tasks) == 0:
        print("No tasks found!")
    else:
        print("Your tasks:")
        for i,task in enumerate(tasks,1):
            if task["done"] == True:
                status = "Completed" 
            else:
                status = "Pending"
            print(i,task["task"],"-",status)
def complete_task():
    view_tasks()
    if len(tasks)>0:
        num = int(input("Enter task number to mark as completed:"))
        if num>=1 and num<=len(tasks):
            tasks[num-1]["done"] = True
            print("Task marked as completed!")
            tasks[num-1]["done"] = True
            save_tasks()
        else:
            print("Invalid task number!")
       
def delete_task():
    view_tasks()
    if len(tasks)>0:
        num = int(input("Enter task number to delete:"))
        if num>=1 and num<=len(tasks):
            removed = tasks.pop(num-1)
            print("Task deleted:",removed["task"])
            removed = tasks.pop(num-1)
            save_tasks()
        else:
            print("Invalid task number!")
add_task()
view_tasks()
while True:
    print("\n ===== TO_DO LIST APP =====")
    print("1.Add Task")
    print("2.View Tasks")
    print("3.Mark aas completed")
    print("4.Delete task")
    print("5.Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting .... See you later")
        break
    else:
        print("Invalid Choice!Please enter 1-3.")

