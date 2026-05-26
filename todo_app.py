"""
Python To-Do List Application
A command-line based task management system that helps users organize their daily tasks efficiently.

Features:
- Add new tasks
- View all tasks
- Update/edit tasks
- Delete tasks
- Mark tasks as completed
- Persistent task storage (using JSON)
- Search functionality
- Task categorization
"""

import json
import os
from datetime import datetime


class ToDoApp:
    """A class to manage and organize tasks efficiently."""
    
    def __init__(self, filename='tasks.json'):
        """
        Initialize the To-Do app.
        
        Args:
            filename (str): The file to store tasks persistently
        """
        self.filename = filename
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from the JSON file if it exists."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as file:
                    self.tasks = json.load(file)
            else:
                self.tasks = []
        except (json.JSONDecodeError, FileNotFoundError):
            self.tasks = []
    
    def save_tasks(self):
        """Save tasks to the JSON file."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.tasks, file, indent=4)
            return True
        except IOError as e:
            print(f"Error saving tasks: {e}")
            return False
    
    def add_task(self, title, description="", category="General", priority="Medium"):
        """
        Add a new task to the list.
        
        Args:
            title (str): The task title
            description (str): Task description (optional)
            category (str): Task category (optional)
            priority (str): Task priority - Low, Medium, High (optional)
        
        Returns:
            bool: True if task added successfully
        """
        if not title or not title.strip():
            print("Error: Task title cannot be empty!")
            return False
        
        task = {
            'id': len(self.tasks) + 1,
            'title': title.strip(),
            'description': description.strip(),
            'category': category.strip(),
            'priority': priority.strip(),
            'completed': False,
            'created_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'completed_date': None
        }
        
        self.tasks.append(task)
        self.save_tasks()
        print(f"Task '{title}' added successfully!")
        return True
    
    def view_tasks(self, filter_by='all'):
        """
        Display all tasks or filtered tasks.
        
        Args:
            filter_by (str): 'all', 'completed', or 'pending'
        """
        if not self.tasks:
            print("No tasks available. Start by adding a new task!")
            return
        
        # Filter tasks based on completion status
        if filter_by == 'completed':
            filtered_tasks = [t for t in self.tasks if t['completed']]
        elif filter_by == 'pending':
            filtered_tasks = [t for t in self.tasks if not t['completed']]
        else:
            filtered_tasks = self.tasks
        
        if not filtered_tasks:
            print(f"No {filter_by} tasks found.")
            return
        
        # Display tasks in a formatted table
        print("\n" + "=" * 100)
        print(f"{'ID':<4} {'Status':<12} {'Title':<25} {'Category':<15} {'Priority':<10} {'Date':<19}")
        print("=" * 100)
        
        for task in filtered_tasks:
            status = "Done" if task['completed'] else "⏳ Pending"
            created_date = task['created_date'][:10]
            print(f"{task['id']:<4} {status:<12} {task['title']:<25} {task['category']:<15} {task['priority']:<10} {created_date:<19}")
        
        print("=" * 100)
        print(f"Total: {len(filtered_tasks)} task(s)\n")
    
    def view_task_details(self, task_id):
        """Display detailed information about a specific task."""
        task = self.find_task(task_id)
        if not task:
            print(f" Task with ID {task_id} not found!")
            return
        
        print("\n" + "=" * 60)
        print(f"Task ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description'] if task['description'] else 'N/A'}")
        print(f"Category: {task['category']}")
        print(f"Priority: {task['priority']}")
        print(f"Status: {'Completed ' if task['completed'] else 'Pending ⏳'}")
        print(f"Created: {task['created_date']}")
        if task['completed_date']:
            print(f"Completed: {task['completed_date']}")
        print("=" * 60 + "\n")
    
    def find_task(self, task_id):
        """
        Find a task by its ID.
        
        Args:
            task_id (int): The task ID to find
        
        Returns:
            dict: The task if found, None otherwise
        """
        try:
            task_id = int(task_id)
            for task in self.tasks:
                if task['id'] == task_id:
                    return task
        except ValueError:
            pass
        return None
    
    def update_task(self, task_id):
        """
        Update/edit an existing task.
        
        Args:
            task_id (int): The ID of the task to update
        """
        task = self.find_task(task_id)
        if not task:
            print(f" Task with ID {task_id} not found!")
            return
        
        print(f"\n Updating Task: {task['title']}")
        print("(Leave blank to keep current value)\n")
        
        # Update title
        new_title = input(f"New title [{task['title']}]: ").strip()
        if new_title:
            task['title'] = new_title
        
        # Update description
        new_description = input(f"New description [{task['description']}]: ").strip()
        if new_description:
            task['description'] = new_description
        
        # Update category
        new_category = input(f"New category [{task['category']}]: ").strip()
        if new_category:
            task['category'] = new_category
        
        # Update priority
        new_priority = input(f"New priority (Low/Medium/High) [{task['priority']}]: ").strip()
        if new_priority and new_priority.lower().capitalize() in ['Low', 'Medium', 'High']:
            task['priority'] = new_priority.capitalize()
        elif new_priority:
            print(" Invalid priority. Priority not changed.")
        
        self.save_tasks()
        print(f"Task '{task['title']}' updated successfully!")
    
    def delete_task(self, task_id):
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
        """
        task = self.find_task(task_id)
        if not task:
            print(f" Task with ID {task_id} not found!")
            return
        
        task_title = task['title']
        confirm = input(f"Are you sure you want to delete '{task_title}'? (yes/no): ").strip().lower()
        
        if confirm == 'yes':
            self.tasks.remove(task)
            self.save_tasks()
            print(f" Task '{task_title}' deleted successfully!")
        else:
            print("Deletion cancelled.")
    
    def mark_completed(self, task_id):
        """
        Mark a task as completed.
        
        Args:
            task_id (int): The ID of the task to mark as completed
        """
        task = self.find_task(task_id)
        if not task:
            print(f" Task with ID {task_id} not found!")
            return
        
        if task['completed']:
            print(f"  Task '{task['title']}' is already completed!")
            return
        
        task['completed'] = True
        task['completed_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.save_tasks()
        print(f"Task '{task['title']}' marked as completed!")
    
    def mark_pending(self, task_id):
        """
        Mark a completed task as pending again.
        
        Args:
            task_id (int): The ID of the task to mark as pending
        """
        task = self.find_task(task_id)
        if not task:
            print(f" Task with ID {task_id} not found!")
            return
        
        if not task['completed']:
            print(f"  Task '{task['title']}' is already pending!")
            return
        
        task['completed'] = False
        task['completed_date'] = None
        self.save_tasks()
        print(f" Task '{task['title']}' marked as pending!")
    
    def search_tasks(self, keyword):
        """
        Search tasks by keyword in title or description.
        
        Args:
            keyword (str): The search keyword
        """
        if not keyword or not keyword.strip():
            print(" Error: Search keyword cannot be empty!")
            return
        
        keyword = keyword.lower()
        results = [
            task for task in self.tasks
            if keyword in task['title'].lower() or keyword in task['description'].lower()
        ]
        
        if not results:
            print(f" No tasks found matching '{keyword}'")
            return
        
        print(f"\n Search results for '{keyword}':")
        print("=" * 100)
        print(f"{'ID':<4} {'Status':<12} {'Title':<25} {'Category':<15} {'Priority':<10} {'Date':<19}")
        print("=" * 100)
        
        for task in results:
            status = "Done" if task['completed'] else "⏳ Pending"
            created_date = task['created_date'][:10]
            print(f"{task['id']:<4} {status:<12} {task['title']:<25} {task['category']:<15} {task['priority']:<10} {created_date:<19}")
        
        print("=" * 100 + "\n")
    
    def get_statistics(self):
        """Display statistics about tasks."""
        total_tasks = len(self.tasks)
        completed_tasks = len([t for t in self.tasks if t['completed']])
        pending_tasks = len([t for t in self.tasks if not t['completed']])
        
        print("\n" + "=" * 50)
        print(" Task Statistics")
        print("=" * 50)
        print(f"Total Tasks: {total_tasks}")
        print(f"Completed: {completed_tasks}")
        print(f"Pending: {pending_tasks}")
        if total_tasks > 0:
            completion_rate = (completed_tasks / total_tasks) * 100
            print(f"Completion Rate: {completion_rate:.1f}%")
        print("=" * 50 + "\n")


def display_menu():
    """Display the main menu options."""
    print("\n" + "=" * 50)
    print(" TO-DO LIST APPLICATION")
    print("=" * 50)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. View pending tasks")
    print("4. View completed tasks")
    print("5. View task details")
    print("6. Update a task")
    print("7. Delete a task")
    print("8. Mark task as completed")
    print("9. Mark task as pending")
    print("10. Search tasks")
    print("11. View statistics")
    print("12. Exit")
    print("=" * 50)


def add_task_interactive(app):
    """Interactively add a new task."""
    print("\n Adding a new task...")
    title = input("Enter task title: ").strip()
    description = input("Enter task description (optional): ").strip()
    category = input("Enter category (default: General): ").strip() or "General"
    priority = input("Enter priority (Low/Medium/High) (default: Medium): ").strip() or "Medium"
    
    if priority.capitalize() not in ['Low', 'Medium', 'High']:
        print(" Invalid priority! Using 'Medium' as default.")
        priority = "Medium"
    
    app.add_task(title, description, category, priority.capitalize())


def main():
    """Main function to run the To-Do List application."""
    print("\n Welcome to the Python To-Do List Application!")
    print("Tasks will be saved automatically to 'tasks.json'")
    
    app = ToDoApp()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-12): ").strip()
        
        if choice == '1':
            add_task_interactive(app)
        
        elif choice == '2':
            app.view_tasks('all')
        
        elif choice == '3':
            app.view_tasks('pending')
        
        elif choice == '4':
            app.view_tasks('completed')
        
        elif choice == '5':
            try:
                task_id = int(input("Enter task ID: "))
                app.view_task_details(task_id)
            except ValueError:
                print("Error: Please enter a valid task ID!")
        
        elif choice == '6':
            try:
                task_id = int(input("Enter task ID to update: "))
                app.update_task(task_id)
            except ValueError:
                print(" Error: Please enter a valid task ID!")
        
        elif choice == '7':
            try:
                task_id = int(input("Enter task ID to delete: "))
                app.delete_task(task_id)
            except ValueError:
                print("Error: Please enter a valid task ID!")
        
        elif choice == '8':
            try:
                task_id = int(input("Enter task ID to mark as completed: "))
                app.mark_completed(task_id)
            except ValueError:
                print("Error: Please enter a valid task ID!")
        
        elif choice == '9':
            try:
                task_id = int(input("Enter task ID to mark as pending: "))
                app.mark_pending(task_id)
            except ValueError:
                print("Error: Please enter a valid task ID!")
        
        elif choice == '10':
            keyword = input("Enter search keyword: ").strip()
            app.search_tasks(keyword)
        
        elif choice == '11':
            app.get_statistics()
        
        elif choice == '12':
            print("\n Thank you for using the To-Do List Application!")
            print("All tasks have been saved. Goodbye!\n")
            break
        
        else:
            print(" Invalid choice! Please select a valid option (1-12).")


if __name__ == "__main__":
    main()
