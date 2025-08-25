from fileinput import filename
import json
from json.tool import main

class Task:
    def __init__(self, title, description, category):
        self.title = title
        self.description = description
        self.category = category
        self.completed = False

    def __repr__(self):
        status = "Completed" if self.completed else "Not Completed"
        return f"Title: {self.title}\nDescription: {self.description}\nCategory: {self.category}\nStatus: {status}\n"

    def mark_completed(self):
        self.completed = True

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "completed": self.completed
        }

        @classmethod
        def from_dict(cls, data):
            task = cls(data['title'], data['description'], data['category'])
            task.completed = data['completed']
            return task

def save_tasks(tasks, filename='tasks.json'):
    with open(filename, 'w') as f:
        json.dump([task.to_dict() for task in tasks], f, indent=4)

def load_tasks(filename='tasks.json'):
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            return [Task.from_dict(item) for item in data]
    except FileNotFoundError:
        return []

def main():
    tasks = load_tasks()
    

    while True:
        print("\n--- Personal To-Do List ---")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as completed")
        print("4. Delete a task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter description: ")
            category = input("Enter category (e.g., Work, Personal, Urgent): ")
            new_task = Task(title, description, category)
            tasks.append(new_task)
            save_tasks(tasks)
            print("Task added successfully!")

        elif choice == '2':
            if not tasks:
                print("No tasks to display.")
            else:
                for i, task in enumerate(tasks):
                    print(f"\nTask {i+1}:")
                    print(task)

        elif choice == '3':
            view_all_tasks_for_selection(tasks)
            if tasks:
                try:
                    task_index = int(input("Enter the number of the task to mark as completed: ")) - 1
                    if 0 <= task_index < len(tasks):
                        tasks[task_index].mark_completed()
                        save_tasks(tasks)
                        print("Task marked as completed!")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == '4':
            view_all_tasks_for_selection(tasks)
            if tasks:
                try:
                    task_index = int(input("Enter the number of the task to delete: ")) - 1
                    if 0 <= task_index < len(tasks):
                        deleted_task = tasks.pop(task_index)
                        save_tasks(tasks)
                        print(f"Task '{deleted_task.title}' deleted successfully!")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == '5':
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

def view_all_tasks_for_selection(tasks):
    if not tasks:
        print("No tasks to display.")
    else:
        for i, task in enumerate(tasks):
            print(f"\n[{i+1}] {task.title} - {'Completed' if task.completed else 'Not Completed'}")

if __name__ == '__main__':
    main()