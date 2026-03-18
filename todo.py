import json

def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def save_tasks(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks,f)

def main():
    tasks = load_tasks()

    while True:
        print("\nTo-Do List")
        print("1. View tasks")
        print("2. Add task")
        print("3. Change task status")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            if not tasks:
                print("No tasks yet.")
            else:
                for i, t in enumerate(tasks):
                    status = "✔" if t["done"] else "❌"
                    print(f"{i + 1}. {t['task']} [{status}]")

        elif choice == "2":
            task = input("Enter task: ")
            tasks.append({"task": task, "done": False})
            save_tasks(tasks)

        elif choice == "3":
            if not tasks:
                print("No tasks to update.")
                continue

            try:
                num = int(input("Enter task number: "))
                index = num - 1

                if 0 <= index < len(tasks):
                    tasks[index]["done"] = not tasks[index]["done"]
                    save_tasks(tasks)
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()