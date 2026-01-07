# In-Memory Task Manager (Console App)

tasks = {}
task_id = 1

def add_task():
    global task_id
    title = input("Task title likho: ")
    tasks[task_id] = {"title": title, "status": "pending"}
    print("✅ Task add ho gaya!")
    task_id += 1

def view_tasks():
    if not tasks:
        print("⚠️ Koi task nahi hai.")
        return
    for id, task in tasks.items():
        print(f"{id}. {task['title']} - {task['status']}")

def update_task():
    id = int(input("Task ID likho: "))
    if id in tasks:
        tasks[id]["status"] = "done"
        print("✅ Task update ho gaya!")
    else:
        print("❌ Task nahi mila.")

def delete_task():
    id = int(input("Task ID likho: "))
    if id in tasks:
        del tasks[id]
        print("🗑️ Task delete ho gaya.")
    else:
        print("❌ Task nahi mila.")

def menu():
    print("\n--- TASK MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

while True:
    menu()
    choice = input("Choice select karo: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("👋 Allah Hafiz")
        break
    else:
        print("❌ Ghalat choice")