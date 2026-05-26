# 📋 Python To-Do List Application

A feature-rich task management application with both **command-line** and **GUI** versions. Organize your daily tasks efficiently with ease!

## 🎯 Features

### Core Functionality
✅ **Add Tasks** - Create new tasks with titles, descriptions, categories, and priority levels  
✅ **View Tasks** - Display all tasks in an organized format  
✅ **Update Tasks** - Edit existing task details  
✅ **Delete Tasks** - Remove tasks with confirmation  
✅ **Mark Completion** - Toggle task completion status  
✅ **Search** - Find tasks by keyword  
✅ **Statistics** - View task completion metrics  
✅ **Persistent Storage** - Tasks saved automatically to JSON file  

### Task Properties
- **Title** - Task name (required)
- **Description** - Detailed information (optional)
- **Category** - Organize by type (General, Work, Personal, Shopping, Health, etc.)
- **Priority** - Set importance level (Low, Medium, High)
- **Status** - Track completion (Pending ⏳ / Completed ✅)
- **Dates** - Auto-tracked creation and completion dates

---

## 📁 Files Included

### 1. **todo_app.py** - Command-Line Version
A fully-featured terminal-based application with menu-driven interface.

### 2. **todo_gui.py** - GUI Version (Tkinter)
A modern graphical interface with intuitive controls and visual task management.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- No external dependencies (uses only standard library)

### Installation

1. **Navigate to the application directory:**
   ```bash
   cd c:\codsoft1
   ```

2. **Verify Python is installed:**
   ```bash
   python --version
   ```

---

## 💻 Running the Applications

### Command-Line Version

**Start the application:**
```bash
python todo_app.py
```

**Menu Options:**
```
1. Add a new task
2. View all tasks
3. View pending tasks
4. View completed tasks
5. View task details
6. Update a task
7. Delete a task
8. Mark task as completed
9. Mark task as pending
10. Search tasks
11. View statistics
12. Exit
```

**Example Usage:**
```
📋 TO-DO LIST APPLICATION
================================================
1. Add a new task
...
12. Exit
================================================
Enter your choice (1-12): 1

✏️ Adding a new task...
Enter task title: Complete project report
Enter task description (optional): Prepare Q1 financial report
Enter category (default: General): Work
Enter priority (Low/Medium/High) (default: Medium): High
✅ Task 'Complete project report' added successfully!
```

### GUI Version

**Start the application:**
```bash
python todo_gui.py
```

**Features:**
- 🎨 Modern graphical interface
- 📋 Sortable task list with multiple columns
- 🔍 Real-time search functionality
- 🎯 Filter by task status (All/Pending/Completed)
- 📊 Statistics dashboard
- 🖱️ Double-click tasks for details
- 💾 Auto-save to JSON file

**Main Controls:**
- **➕ Add Task** - Open dialog to create new task
- **✏️ Edit** - Modify selected task
- **✅ Mark Complete** - Mark task as done
- **🗑️ Delete** - Remove task
- **📊 Statistics** - View completion metrics

---

## 📊 Task Management Workflow

### Adding a Task

**CLI Version:**
```
Enter your choice (1-12): 1
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
Enter category (default: General): Shopping
Enter priority (Low/Medium/High) (default: Medium): Medium
✅ Task 'Buy groceries' added successfully!
```

**GUI Version:**
- Click "➕ Add Task" button
- Fill in task details in the dialog
- Click "Save"

### Viewing Tasks

**CLI - All Tasks:**
```
Enter your choice (1-12): 2
==================================================
ID  Status      Title              Category  Priority  Date
==================================================
1   ⏳ Pending   Buy groceries      Shopping  Medium    2026-05-24
2   ✅ Done      Finish project     Work      High      2026-05-23
==================================================
Total: 2 task(s)
```

**CLI - Completed Only:**
```
Enter your choice (1-12): 4
(Shows only completed tasks)
```

**GUI:**
- All tasks visible in the Treeview
- Use filter buttons to show specific tasks
- Use search box for keyword filtering

### Updating a Task

**CLI Version:**
```
Enter your choice (1-12): 6
Enter task ID to update: 1
📝 Updating Task: Buy groceries
New title [Buy groceries]: Get groceries from Walmart
New description [Milk, eggs, bread]: Milk, eggs, bread, butter
New category [Shopping]: Shopping
New priority [Medium]: High
✅ Task 'Get groceries from Walmart' updated successfully!
```

**GUI Version:**
- Select task in the list
- Click "✏️ Edit"
- Modify fields and click "Update"

### Marking Tasks Complete

**CLI Version:**
```
Enter your choice (1-12): 8
Enter task ID to mark as completed: 1
✅ Task 'Get groceries from Walmart' marked as completed!
```

**GUI Version:**
- Select task in the list
- Click "✅ Mark Complete"

### Deleting a Task

**CLI Version:**
```
Enter your choice (1-12): 7
Enter task ID to delete: 1
Are you sure you want to delete 'Get groceries from Walmart'? (yes/no): yes
✅ Task 'Get groceries from Walmart' deleted successfully!
```

**GUI Version:**
- Select task in the list
- Click "🗑️ Delete"
- Confirm in dialog

### Searching Tasks

**CLI Version:**
```
Enter your choice (1-12): 10
Enter search keyword: grocery
🔍 Search results for 'grocery':
==================================================
ID  Status      Title              Category  Priority  Date
==================================================
1   ⏳ Pending   Get groceries      Shopping  Medium    2026-05-24
==================================================
```

**GUI Version:**
- Type in the search box
- Results update in real-time

### Viewing Statistics

**CLI Version:**
```
Enter your choice (1-12): 11
📊 Task Statistics
==================================================
Total Tasks: 10
Completed: 7
Pending: 3
Completion Rate: 70.0%
==================================================
```

**GUI Version:**
- Click "📊 Statistics" button
- View completion metrics in dialog

---

## 💾 Data Storage

All tasks are automatically saved to a file named **`tasks.json`** in the application directory.

**File Structure:**
```json
[
    {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "category": "Shopping",
        "priority": "Medium",
        "completed": false,
        "created_date": "2026-05-24 10:30:15",
        "completed_date": null
    },
    {
        "id": 2,
        "title": "Complete project",
        "description": "Finish Q1 report",
        "category": "Work",
        "priority": "High",
        "completed": true,
        "created_date": "2026-05-23 09:15:20",
        "completed_date": "2026-05-24 14:45:00"
    }
]
```

**Important Notes:**
- Do NOT manually edit `tasks.json` while the application is running
- The file is created automatically on first use
- Backup your `tasks.json` file regularly
- Tasks are preserved between application sessions

---

## 🎨 Category Options

The application supports the following task categories:
- **General** - Default category
- **Work** - Professional/career tasks
- **Personal** - Personal tasks
- **Shopping** - Shopping lists
- **Health** - Health and fitness
- **Other** - Custom category

---

## ⚡ Quick Tips

### CLI Tips
1. **Input Validation:** Invalid inputs are handled gracefully
2. **Exit Safely:** Always use option 12 to exit (ensures data is saved)
3. **Task IDs:** Use task IDs for all operations (view, update, delete)
4. **Shortcuts:** Leave fields blank in update mode to keep current values

### GUI Tips
1. **Double-Click:** Double-click any task row to view full details
2. **Search:** Real-time search filters tasks as you type
3. **Filter:** Use radio buttons to view specific task categories
4. **Selection:** Click task row to select before editing/deleting
5. **Status Bar:** Check the status bar for operation confirmations

---

## 🔄 Example Workflow

**Scenario:** Manage weekly tasks

1. **Start the app** (CLI or GUI)
2. **Add tasks:**
   - "Monday: Team meeting" (Work, High)
   - "Buy milk" (Shopping, Medium)
   - "Gym session" (Health, Medium)
3. **View all tasks** to confirm
4. **As you complete tasks:**
   - Mark them as complete
   - View statistics to track progress
5. **End of week:**
   - Search for completed "Work" tasks
   - Archive or delete old tasks
6. **Exit safely**

---

## 🛠️ Customization

### Adding New Categories

**CLI Version:**
In the `add_task` function, modify:
```python
category = input("Enter category (default: General): ").strip() or "General"
```

**GUI Version:**
In the `create_widgets` function, modify:
```python
values=["General", "Work", "Personal", "Shopping", "Health", "Other", "YourCategory"]
```

### Changing Priority Levels

Modify priority validation in both versions:
```python
if new_priority.capitalize() not in ['Low', 'Medium', 'High']:
```

---

## ⚠️ Troubleshooting

### Issue: "tasks.json not found"
**Solution:** This is normal on first run. The file will be created automatically when you add your first task.

### Issue: Tasks not saving
**Solution:** 
- Ensure you have write permissions in the application directory
- Check that disk space is available
- Exit properly (use option 12 in CLI)

### Issue: GUI window not opening
**Solution:**
- Ensure Tkinter is installed: `python -m tkinter`
- On Linux: `sudo apt-get install python3-tk`

### Issue: Tasks disappearing
**Solution:**
- Use option 12 (CLI) or close the window properly (GUI) to ensure saving
- Don't delete `tasks.json` while app is running

---

## 📝 Code Highlights

### Object-Oriented Design (GUI)
The `ToDoAppGUI` class encapsulates all GUI logic with methods for each operation.

### Modular Functions (CLI)
Separate functions handle different operations for readability.

### Error Handling
Both versions include try-except blocks for robust error management.

### JSON Persistence
Tasks automatically serialize to JSON for persistent storage.

### User-Friendly Feedback
Clear status messages and emojis provide visual feedback.

---

## 🎓 Learning Outcomes

This project demonstrates:
✅ Object-oriented programming principles  
✅ File I/O and JSON handling  
✅ GUI development with Tkinter  
✅ Command-line interfaces  
✅ Data persistence  
✅ Error handling and validation  
✅ Function design and modularity  
✅ List and dictionary operations  

---

## 📄 License

Free to use and modify for educational purposes.

---

## 🤝 Contributing

Feel free to enhance this application with:
- Due date tracking
- Task reminders/notifications
- Data export to CSV/Excel
- Cloud synchronization
- Task templates
- Recurring tasks

---

## 📞 Support

For issues or suggestions:
1. Check the Troubleshooting section above
2. Review the code comments for technical details
3. Test with sample tasks first

---

## ✨ Features Checklist

- ✅ Add tasks with multiple properties
- ✅ View all tasks or filtered views
- ✅ Update/edit existing tasks
- ✅ Delete tasks with confirmation
- ✅ Mark tasks as completed
- ✅ Search functionality
- ✅ Statistics dashboard
- ✅ Persistent JSON storage
- ✅ Error handling and validation
- ✅ User-friendly interface (CLI & GUI)
- ✅ Beginner-friendly code with comments
- ✅ Professional presentation

---

**Happy Task Managing! 🎉**

*Created with ❤️ for efficient productivity*
