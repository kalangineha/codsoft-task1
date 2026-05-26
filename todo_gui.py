"""
Python To-Do List Application - GUI Version using Tkinter
A graphical task management system with an intuitive user interface.

Features:
- Add new tasks
- View all tasks with scrollable list
- Update/edit tasks
- Delete tasks
- Mark tasks as completed
- Search functionality
- Task categorization and priority levels
- Statistics dashboard
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime


class ToDoAppGUI:
    """A Tkinter-based GUI for the To-Do List application."""
    
    def __init__(self, root):
        """
        Initialize the To-Do GUI application.
        
        Args:
            root (tk.Tk): The root window
        """
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("900x650")
        self.root.resizable(True, True)
        
        self.filename = 'tasks.json'
        self.tasks = []
        self.load_tasks()
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Create GUI components
        self.create_widgets()
        self.refresh_task_list()
    
    def load_tasks(self):
        """Load tasks from the JSON file."""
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
        except IOError:
            messagebox.showerror("Error", "Failed to save tasks!")
            return False
    
    def create_widgets(self):
        """Create all GUI components."""
        # Header Frame
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        title_label = ttk.Label(
            header_frame,
            text="My To-Do List",
            font=("Arial", 18, "bold")
        )
        title_label.pack(side=tk.LEFT)
        
        # Control Buttons Frame (Top)
        button_frame_top = ttk.Frame(self.root)
        button_frame_top.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(
            button_frame_top,
            text="Add Task",
            command=self.add_task_dialog
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame_top,
            text="Edit",
            command=self.edit_task_dialog
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame_top,
            text="Mark Complete",
            command=self.mark_completed
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame_top,
            text="Delete",
            command=self.delete_task
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame_top,
            text="Statistics",
            command=self.show_statistics
        ).pack(side=tk.LEFT, padx=5)
        
        # Search Frame
        search_frame = ttk.LabelFrame(self.root, text="🔍 Search Tasks", padding=10)
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.refresh_task_list())
        
        ttk.Label(search_frame, text="Search by title or description:").pack(side=tk.LEFT, padx=5)
        ttk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Filter Frame
        filter_frame = ttk.LabelFrame(self.root, text="🎯 Filter Tasks", padding=10)
        filter_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.filter_var = tk.StringVar(value="all")
        
        ttk.Radiobutton(
            filter_frame,
            text="All Tasks",
            variable=self.filter_var,
            value="all",
            command=self.refresh_task_list
        ).pack(side=tk.LEFT, padx=10)
        
        ttk.Radiobutton(
            filter_frame,
            text="Pending Tasks",
            variable=self.filter_var,
            value="pending",
            command=self.refresh_task_list
        ).pack(side=tk.LEFT, padx=10)
        
        ttk.Radiobutton(
            filter_frame,
            text="Completed Tasks",
            variable=self.filter_var,
            value="completed",
            command=self.refresh_task_list
        ).pack(side=tk.LEFT, padx=10)
        
        # Task List Frame with Treeview
        list_frame = ttk.LabelFrame(self.root, text="📝 Tasks", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Create Treeview with multiple columns
        columns = ('ID', 'Status', 'Title', 'Priority', 'Category', 'Date')
        self.task_tree = ttk.Treeview(
            list_frame,
            columns=columns,
            height=15,
            yscrollcommand=scrollbar.set,
            show='headings'
        )
        scrollbar.config(command=self.task_tree.yview)
        
        # Define column headings and widths
        self.task_tree.column('ID', width=40, anchor=tk.CENTER)
        self.task_tree.column('Status', width=80, anchor=tk.CENTER)
        self.task_tree.column('Title', width=250, anchor=tk.W)
        self.task_tree.column('Priority', width=80, anchor=tk.CENTER)
        self.task_tree.column('Category', width=120, anchor=tk.CENTER)
        self.task_tree.column('Date', width=120, anchor=tk.CENTER)
        
        self.task_tree.heading('ID', text='ID')
        self.task_tree.heading('Status', text='Status')
        self.task_tree.heading('Title', text='Title')
        self.task_tree.heading('Priority', text='Priority')
        self.task_tree.heading('Category', text='Category')
        self.task_tree.heading('Date', text='Date')
        
        # Bind double-click to view details
        self.task_tree.bind('<Double-1>', lambda e: self.view_task_details())
        
        self.task_tree.pack(fill=tk.BOTH, expand=True)
        
        # Status Bar Frame
        status_frame = ttk.Frame(self.root)
        status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.status_label = ttk.Label(
            status_frame,
            text="Ready",
            relief=tk.SUNKEN
        )
        self.status_label.pack(fill=tk.X)
    
    def find_task(self, task_id):
        """Find a task by its ID."""
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None
    
    def add_task_dialog(self):
        """Open dialog to add a new task."""
        # Create a new top-level window
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Task")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        ttk.Label(dialog, text="Task Title:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        title_entry = ttk.Entry(dialog, width=40)
        title_entry.grid(row=0, column=1, padx=10, pady=10)
        
        # Description
        ttk.Label(dialog, text="Description:", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky=tk.NW, padx=10, pady=10)
        description_text = tk.Text(dialog, width=40, height=4)
        description_text.grid(row=1, column=1, padx=10, pady=10)
        
        # Category
        ttk.Label(dialog, text="Category:", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky=tk.W, padx=10, pady=10)
        category_var = tk.StringVar(value="General")
        category_combo = ttk.Combobox(
            dialog,
            textvariable=category_var,
            values=["General", "Work", "Personal", "Shopping", "Health", "Other"],
            state="readonly",
            width=37
        )
        category_combo.grid(row=2, column=1, padx=10, pady=10)
        
        # Priority
        ttk.Label(dialog, text="Priority:", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky=tk.W, padx=10, pady=10)
        priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(
            dialog,
            textvariable=priority_var,
            values=["Low", "Medium", "High"],
            state="readonly",
            width=37
        )
        priority_combo.grid(row=3, column=1, padx=10, pady=10)
        
        # Buttons
        def save_task():
            title = title_entry.get().strip()
            description = description_text.get("1.0", tk.END).strip()
            category = category_var.get()
            priority = priority_var.get()
            
            if not title:
                messagebox.showerror("Error", "Task title cannot be empty!")
                return
            
            task = {
                'id': len(self.tasks) + 1,
                'title': title,
                'description': description,
                'category': category,
                'priority': priority,
                'completed': False,
                'created_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'completed_date': None
            }
            
            self.tasks.append(task)
            self.save_tasks()
            self.refresh_task_list()
            self.update_status(f"Task '{title}' added successfully!")
            dialog.destroy()
            messagebox.showinfo("Success", f"Task '{title}' added successfully!")
        
        button_frame = ttk.Frame(dialog)
        button_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        ttk.Button(button_frame, text="Save", command=save_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def edit_task_dialog(self):
        """Open dialog to edit the selected task."""
        selected_item = self.task_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a task to edit!")
            return
        
        task_id = int(self.task_tree.item(selected_item)['values'][0])
        task = self.find_task(task_id)
        
        if not task:
            messagebox.showerror("Error", "Task not found!")
            return
        
        # Create edit dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Task")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        ttk.Label(dialog, text="Task Title:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        title_entry = ttk.Entry(dialog, width=40)
        title_entry.insert(0, task['title'])
        title_entry.grid(row=0, column=1, padx=10, pady=10)
        
        # Description
        ttk.Label(dialog, text="Description:", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky=tk.NW, padx=10, pady=10)
        description_text = tk.Text(dialog, width=40, height=4)
        description_text.insert("1.0", task['description'])
        description_text.grid(row=1, column=1, padx=10, pady=10)
        
        # Category
        ttk.Label(dialog, text="Category:", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky=tk.W, padx=10, pady=10)
        category_var = tk.StringVar(value=task['category'])
        category_combo = ttk.Combobox(
            dialog,
            textvariable=category_var,
            values=["General", "Work", "Personal", "Shopping", "Health", "Other"],
            state="readonly",
            width=37
        )
        category_combo.grid(row=2, column=1, padx=10, pady=10)
        
        # Priority
        ttk.Label(dialog, text="Priority:", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky=tk.W, padx=10, pady=10)
        priority_var = tk.StringVar(value=task['priority'])
        priority_combo = ttk.Combobox(
            dialog,
            textvariable=priority_var,
            values=["Low", "Medium", "High"],
            state="readonly",
            width=37
        )
        priority_combo.grid(row=3, column=1, padx=10, pady=10)
        
        # Buttons
        def update_task():
            task['title'] = title_entry.get().strip()
            task['description'] = description_text.get("1.0", tk.END).strip()
            task['category'] = category_var.get()
            task['priority'] = priority_var.get()
            
            if not task['title']:
                messagebox.showerror("Error", "Task title cannot be empty!")
                return
            
            self.save_tasks()
            self.refresh_task_list()
            self.update_status(f"Task updated successfully!")
            dialog.destroy()
            messagebox.showinfo("Success", "Task updated successfully!")
        
        button_frame = ttk.Frame(dialog)
        button_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        ttk.Button(button_frame, text="Update", command=update_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def mark_completed(self):
        """Mark selected task as completed."""
        selected_item = self.task_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a task to mark as completed!")
            return
        
        task_id = int(self.task_tree.item(selected_item)['values'][0])
        task = self.find_task(task_id)
        
        if not task:
            messagebox.showerror("Error", "Task not found!")
            return
        
        if task['completed']:
            messagebox.showwarning("Warning", "This task is already completed!")
            return
        
        task['completed'] = True
        task['completed_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.save_tasks()
        self.refresh_task_list()
        self.update_status(f"Task '{task['title']}' marked as completed!")
        messagebox.showinfo("Success", f"Task '{task['title']}' marked as completed!")
    
    def delete_task(self):
        """Delete the selected task."""
        selected_item = self.task_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return
        
        task_id = int(self.task_tree.item(selected_item)['values'][0])
        task = self.find_task(task_id)
        
        if not task:
            messagebox.showerror("Error", "Task not found!")
            return
        
        if messagebox.askyesno("Confirm", f"Are you sure you want to delete '{task['title']}'?"):
            self.tasks.remove(task)
            self.save_tasks()
            self.refresh_task_list()
            self.update_status(f"Task '{task['title']}' deleted!")
    
    def view_task_details(self):
        """View detailed information about the selected task."""
        selected_item = self.task_tree.selection()
        if not selected_item:
            return
        
        task_id = int(self.task_tree.item(selected_item)['values'][0])
        task = self.find_task(task_id)
        
        if not task:
            messagebox.showerror("Error", "Task not found!")
            return
        
        details = f"""
Task Details:
{'='*40}
ID: {task['id']}
Title: {task['title']}
Description: {task['description'] if task['description'] else 'N/A'}
Category: {task['category']}
Priority: {task['priority']}
Status: {'Completed' if task['completed'] else 'Pending'}
Created: {task['created_date']}
Completed: {task['completed_date'] if task['completed_date'] else 'N/A'}
"""
        messagebox.showinfo("Task Details", details)
    
    def show_statistics(self):
        """Display task statistics."""
        total_tasks = len(self.tasks)
        completed_tasks = len([t for t in self.tasks if t['completed']])
        pending_tasks = len([t for t in self.tasks if not t['completed']])
        
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        stats = f"""
Task Statistics
{'='*40}
Total Tasks: {total_tasks}
Completed: {completed_tasks}
Pending: {pending_tasks}
Completion Rate: {completion_rate:.1f}%
"""
        messagebox.showinfo("Statistics", stats)
    
    def refresh_task_list(self):
        """Refresh the task list display."""
        # Clear existing items
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        
        # Get search and filter values
        search_keyword = self.search_var.get().lower()
        filter_type = self.filter_var.get()
        
        # Filter and sort tasks
        filtered_tasks = []
        for task in self.tasks:
            # Apply filter
            if filter_type == 'completed' and not task['completed']:
                continue
            if filter_type == 'pending' and task['completed']:
                continue
            
            # Apply search
            if search_keyword:
                if search_keyword not in task['title'].lower() and search_keyword not in task['description'].lower():
                    continue
            
            filtered_tasks.append(task)
        
        # Add tasks to treeview
        for task in filtered_tasks:
            status = "Done" if task['completed'] else "Pending"
            created_date = task['created_date'][:10]
            
            self.task_tree.insert(
                '',
                tk.END,
                values=(
                    task['id'],
                    status,
                    task['title'][:50],
                    task['priority'],
                    task['category'],
                    created_date
                )
            )
        
        # Update status
        total = len(self.tasks)
        filtered = len(filtered_tasks)
        self.update_status(f"Total: {total} | Displayed: {filtered}")
    
    def update_status(self, message):
        """Update the status bar message."""
        self.status_label.config(text=message)


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = ToDoAppGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
