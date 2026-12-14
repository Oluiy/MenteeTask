import json
from dataclasses import asdict
from datetime import datetime

from models.task import Task, TaskStatus

JSON_FILE = "tasks.json"

# create json file
def create_json(added_task, filename: str = JSON_FILE,):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(added_task, f, indent=3)
    


#save task
def save_tasks(tasks: list[Task]):
    serialized_task = []
    for task in tasks:
        task_dict = asdict(task)
        task_dict["status"] = task.status.name
        task_dict["created_at"] = task.created_at.isoformat()
        task_dict["updated_at"] = task.updated_at.isoformat()

        serialized_task.append(task_dict)

    create_json(serialized_task)
        

# Add Task
def add_task(current_tasks: list[Task]):
    description = input("Enter the Task description: ")
    if not description:
        print("description cannot be empty")
        return
    
    print("\nSelect Task Status:")
    print("1. ToDo")
    print("2. InProgress")
    print("3. Done")

    status_choice = input("Enter choice (1-3) [Default: 1]: ").strip()
    if status_choice == "2":
        status = TaskStatus.InProgress
    elif status_choice == "3":
        status = TaskStatus.Done
    else:
        status = TaskStatus.ToDo 

    next_id = max([task.id for task in current_tasks], default=0) + 1
    
    new_task = Task (
        id=next_id,
        description=description,
        status=status,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )

    current_tasks.append(new_task)
    save_tasks(current_tasks)
    
    print(f"\nTask #{next_id} ('{description}') added successfully!")

#Update a Task
def update_task(current_tasks: list[Task]):
    #get task Id
    # Update, append and save
    try:
        task_id = int(input("Enter the ID of the task to update: "))
    except ValueError:
        print("❌ Invalid ID. Please enter a valid number.")
        return

    specific_task = None
    for task in current_tasks:
        if task.id == task_id:
            specific_task = task
            break
            
    if specific_task is None:
        print(f"❌ Task with ID #{task_id} not found.")
        return

    print(f"\nUpdating Task #{specific_task.id}: '{specific_task.description}' [{specific_task.status.name}]")

    print("\nSelect New Status (Leave blank to keep current):")
    print("1. ToDo")
    print("2. InProgress")
    print("3. Done")
    status_choice = input("Enter choice (1-3): ").strip()

    if status_choice == "1":
        specific_task.status = TaskStatus.ToDo
    elif status_choice == "2":
        specific_task.status = TaskStatus.InProgress
    elif status_choice == "3":
        specific_task.status = TaskStatus.Done
    
    specific_task.updated_at = datetime.now()
    
    save_tasks(current_tasks)
    print(f"Task #{task_id} updated successfully!")

# Delete a Task
def delete_task(current_tasks: list[Task]):
    try:
        task_id = int(input("Enter the ID of the task to update: "))
    except ValueError:
        print("❌ Invalid ID. Please enter a valid number.")
        return

    specific_task = None
    for task in current_tasks:
        if task.id == task_id:
            specific_task = task
            break
            
    if specific_task is None:
        print(f"❌ Task with ID #{task_id} not found.")
        return

    print(f"\nDeleting Task #{specific_task.id}: '{specific_task.description}' [{specific_task.status.name}]")

    current_tasks.remove(specific_task)
    save_tasks(current_tasks)
    print(f"Task #{task_id} deleted successfully.")

    
# List all tasks
def list_all(filename = JSON_FILE):
    try:
        with open(filename, "r", encoding="utf-8") as r:
            all_text = json.load(r)
    except FileNotFoundError:
        return []

    all_tasks = []
    for item in all_text:
        task = Task(
            id = item["id"],
            description = item["description"],
            status = TaskStatus[item["status"]],
            created_at=datetime.fromisoformat(item["created_at"]),
            updated_at=datetime.fromisoformat(item["updated_at"])
        )

        all_tasks.append(task)
    return all_tasks
    


# Filter all tasks by status
def filter_by(status_choice, filename = JSON_FILE):
    with open(filename, "r", encoding="utf-8") as r:
        unfiltered = json.load(r)

    print("Filter output by Status")
    print("1. ToDo")
    print("2. InProgress")
    print("3. Done")

    if status_choice == "2":
        status = TaskStatus.InProgress       
    elif status_choice == "3":
        status = TaskStatus.Done
    else:
        status = TaskStatus.ToDo

    filtered_tasks = []
    for task in unfiltered:
        if task["status"] == status.name:
            filtered_tasks.append(task)

    print(f"\n--- Tasks with status: {status.name} ---")
    if not filtered_tasks:
        print("No tasks found matching this status.")
        return

    for task in filtered_tasks:
        print(f"[{task['id']}] {task['description']}")
