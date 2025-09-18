FILENAME = "todo.txt"

def add_task(task):
    with open(FILENAME, "a") as file:
        file.write(task + "\n")

def list_tasks():
    with open(FILENAME, "r") as file:
        tasks = file.readlines()
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task.strip()}")

def delete_task(index):
    with open(FILENAME, "r") as file:
        tasks = file.readlines()
    if 0 < index <= len(tasks):
        del tasks[index - 1]
        with open(FILENAME, "w") as file:
            file.writelines(tasks)

while True:
    print("\n1. Add Task\n2. List Tasks\n3. Delete Task\n4. Exit")
    choice = input("Choose: ")
    if choice == '1':
        add_task(input("Enter task: "))
    elif choice == '2':
        list_tasks()
    elif choice == '3':
        delete_task(int(input("Enter task number: ")))
    else:
        break
