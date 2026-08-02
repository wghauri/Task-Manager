import json
from datetime import datetime

file_name = "todo_list.json"

def load_tasks():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except:
        return {"tasks": []}
    
def save_tasks(tasks):
    try:
        with open(file_name, "w") as file:
            json.dump(tasks, file)
    except:
        print("Failed to save.")

def view_tasks(tasks):
    print()
    task_list = tasks["tasks"]
    if task_list:
        print("Your To-Do List: ")
        print("-" * 75)
        for idx, task in enumerate(task_list):
            status = "[Completed]" if task["complete"] else "[Pending]"
            output = [f"{idx + 1}. {task['description']} | {status}"]
            if task.get("due_date"):
                output.append(f"Due: {task['due_date']}")
            if task.get("category"):
                output.append(f"Category: {task['category']}")
            print(" | ".join(output))
            
            print("-" * 75)
    else:
        print("No tasks to display.")

def create_tasks(tasks):
    description = input("Enter the task description: ").strip()
    if description:
        due_date = input("Enter due date (e.g., June 1, 2026) or press Enter to skip: ").strip()
        if due_date:
            try:
                due_date = datetime.strptime(due_date, "%B %d, %Y")
                due_date = datetime.strftime(due_date, "%B %d, %Y")
            except ValueError:
                print("Invalid date format. No due date will be set.")
                due_date = None
        else:
            due_date = None
        
        category = input("Enter the category (e.g., work, personal) or press Enter to skip: ").strip()
        if not category:
            category = None

        tasks["tasks"].append({"description": description, 
                               "complete": False, 
                               "due_date": due_date,
                               "category": category})
        save_tasks(tasks)
        print("\nTask added.")
    else:
        print("\nDescription cannot be empty.")
    

def mark_task_complete(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to mark as complete: ").strip())
        if 1 <= task_num <= len(tasks["tasks"]):
            tasks["tasks"][task_num - 1]["complete"] = True
            save_tasks(tasks)
            print("\nTask marked as complete.")
        else:
            print("\nInvalid task number.")
    except:
        print("\nEnter a valid number.")

def edit_task(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to edit: ").strip())
        
        if 1 <= task_num <= len(tasks["tasks"]):
            task = tasks["tasks"][task_num - 1]
            print(f"\nCurrent Description: {task['description']}")
            new_desc = input("Enter the new description: ").strip()
            if new_desc:
                task["description"] = new_desc
                save_tasks(tasks)
                print("\nTask updated.")
            else:
                print("\nDescription unchanged.")
        else:
            print("\nInvalid task number.")
    except:
        print("\nEnter a valid number.")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to delete: ").strip())
        if 1 <= task_num <= len(tasks["tasks"]):
            tasks["tasks"].pop(task_num - 1)
            save_tasks(tasks)
            print("\nTask removed.")
        else:
            print("\nInvalid task number.")
    except:
        print("\nEnter a valid number.")

def clear_completed_tasks(tasks):
    confirm = input("\nClear all completed tasks? ").strip().lower()
    if confirm in ["yes", "y"]:
        tasks["tasks"] = [task for task in tasks["tasks"] if not task["complete"]]
        print("\nCompleted tasks cleared.")
        save_tasks(tasks)
    else:
        pass
    
def main():
    tasks = load_tasks()
    
    while True:
        print("\nTo-Do List Manager")
        print("-------------------")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Edit Task")
        print("5. Remove Task")
        print("6. Clear Completed Tasks")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            create_tasks(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            edit_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            clear_completed_tasks(tasks)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again")

main()
