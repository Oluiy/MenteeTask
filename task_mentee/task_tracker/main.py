import sys

from service import task_service


def main():
    print("Hi User, Welcome to your personalized Task Tracker\n")

    tasks_list = task_service.list_all()

    while True:
        print("\nWhat would you like to do?")
        print("1. Add a task")
        print("2. Update a task")
        print("3. Delete a task")
        print("4. View all tasks")
        print("5. Filter tasks by status")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            # Add task mutates our list and saves it
            task_service.add_task(tasks_list)
            
        elif choice == "2":
            task_service.update_task(tasks_list)
            
        elif choice == "3":
            task_service.delete_task(tasks_list)
            
        elif choice == "4":
            all = task_service.list_all()
            print(all)
            
        elif choice == "5":
            print("\nSelect status to filter by:")
            print("1. ToDo")
            print("2. InProgress")
            print("3. Done")
            status_choice = input("Enter status number: ").strip()
            # Calling your filter function
            task_service.filter_by(status_choice)
            
        elif choice == "6":
            print("\nGoodbye! Thanks for tracking your tasks.")
            sys.exit()
            
        else:
            print("❌ Invalid choice. Please pick a number from 1 to 6.")

if __name__ == "__main__":
    main()