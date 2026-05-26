# 🧪 Testing & Demo Guide - Python To-Do List Application

## Overview
This guide provides step-by-step walkthroughs for testing both the CLI and GUI versions of the To-Do List application, with realistic usage scenarios.

---

## Part 1: CLI Version Testing

### Test 1: Basic Task Creation

**Objective:** Add tasks with different properties

**Steps:**
```
1. Run: python todo_app.py
2. Choose option: 1 (Add a new task)
3. Task 1:
   - Title: "Learn Python"
   - Description: "Complete Chapter 5 of Python guide"
   - Category: Personal
   - Priority: Medium
4. Repeat for tasks 2 and 3:
   - Task 2: "Prepare presentation" | Work | High
   - Task 3: "Buy office supplies" | Shopping | Low
```

**Expected Output:**
```
✅ Task 'Learn Python' added successfully!
✅ Task 'Prepare presentation' added successfully!
✅ Task 'Buy office supplies' added successfully!
```

---

### Test 2: View Tasks with Filters

**Objective:** Display tasks using different view options

**Steps:**
```
1. Option 2: View all tasks
   Expected: All 3 tasks displayed in table format

2. Option 3: View pending tasks
   Expected: All 3 tasks shown (all are pending)

3. Option 4: View completed tasks
   Expected: "No completed tasks found"
```

**Verify:**
- ✅ Tasks displayed in formatted table
- ✅ ID, Status, Title, Priority, Category, Date columns visible
- ✅ Correct task count shown

---

### Test 3: Task Completion

**Objective:** Mark a task as completed

**Steps:**
```
1. Choose option: 8 (Mark task as completed)
2. Enter task ID: 1 (Learn Python)
3. Verify success message
4. Choose option: 4 (View completed tasks)
```

**Expected Output:**
```
✅ Task 'Learn Python' marked as completed!

View completed tasks shows:
ID  Status      Title            Category  Priority
1   ✅ Done     Learn Python     Personal  Medium
```

---

### Test 4: Update Task

**Objective:** Edit task details

**Steps:**
```
1. Choose option: 6 (Update a task)
2. Enter task ID: 2
3. Update only Priority (leave others blank):
   New priority: High (already high, keep same)
4. Update Title: "Prepare Q2 presentation"
5. Leave description blank
```

**Expected Output:**
```
📝 Updating Task: Prepare presentation
(Leave blank to keep current value)

✅ Task 'Prepare Q2 presentation' updated successfully!
```

---

### Test 5: Search Functionality

**Objective:** Find tasks by keyword

**Steps:**
```
1. Choose option: 10 (Search tasks)
2. Search keyword: "presentation"
```

**Expected Output:**
```
🔍 Search results for 'presentation':
ID  Status      Title                Category  Priority
2   ⏳ Pending   Prepare Q2 presentation  Work  High
```

---

### Test 6: Statistics

**Objective:** View completion metrics

**Steps:**
```
1. Choose option: 11 (View statistics)
```

**Expected Output:**
```
📊 Task Statistics
==================================================
Total Tasks: 3
Completed: 1
Pending: 2
Completion Rate: 33.3%
==================================================
```

---

### Test 7: Task Deletion

**Objective:** Delete a task with confirmation

**Steps:**
```
1. Choose option: 7 (Delete a task)
2. Enter task ID: 3
3. Confirm: yes
```

**Expected Output:**
```
Are you sure you want to delete 'Buy office supplies'? (yes/no): yes
✅ Task 'Buy office supplies' deleted successfully!
```

**Verify:**
- ✅ Task removed from list
- ✅ Total task count decreased
- ✅ tasks.json updated

---

### Test 8: Invalid Input Handling

**Objective:** Verify error handling

**Test Cases:**
```
1. Add task with empty title
   Expected: ❌ Error: Task title cannot be empty!

2. Enter invalid option in menu
   Expected: ❌ Invalid choice! Please select a valid option (1-12).

3. Search with invalid task ID
   Expected: ❌ Task with ID 999 not found!

4. Enter invalid priority
   Expected: ⚠️  Invalid priority! Using 'Medium' as default.
```

---

### Test 9: Mark Pending

**Objective:** Revert a completed task to pending

**Steps:**
```
1. Choose option: 9 (Mark task as pending)
2. Enter task ID: 1
```

**Expected Output:**
```
✅ Task 'Learn Python' marked as pending!
```

---

### Test 10: Data Persistence

**Objective:** Verify tasks save and load correctly

**Steps:**
```
1. Add 2-3 tasks
2. View statistics (note total)
3. Exit: Choose option 12
4. Run: python todo_app.py (restart)
5. View all tasks
```

**Expected Output:**
```
Tasks from previous session are displayed
Total count matches what was saved
tasks.json file exists with all data
```

---

## Part 2: GUI Version Testing

### Test 1: Application Launch

**Steps:**
```
1. Run: python todo_gui.py
2. Verify window appears with:
   - Title: "📋 To-Do List Application"
   - All buttons visible
   - Search box active
   - Filter options (All/Pending/Completed)
   - Empty task list
```

---

### Test 2: Add Task via GUI

**Steps:**
```
1. Click "➕ Add Task" button
2. Fill in form:
   - Title: "Complete presentation"
   - Description: "Prepare slides and notes"
   - Category: Work (select from dropdown)
   - Priority: High (select from dropdown)
3. Click "Save"
4. Verify success message
```

**Expected Output:**
```
Dialog closes
Success message appears
Task appears in list with ID 1
```

---

### Test 3: Add Multiple Tasks

**Steps:**
```
1. Click "➕ Add Task" 4 more times
   Task 2: "Buy groceries" | Shopping | Medium
   Task 3: "Gym session" | Health | Medium
   Task 4: "Review code" | Work | High
   Task 5: "Read documentation" | Personal | Low
```

**Verify:**
- ✅ All 5 tasks visible in list
- ✅ Each has unique ID (1-5)
- ✅ Correct status shown for each

---

### Test 4: Search in Real-Time

**Steps:**
```
1. Type in search box: "work"
2. Observe list updates automatically
3. Clear search box
4. Type: "gym"
5. Type: "xyz" (no matches)
```

**Expected Behavior:**
```
- Typing "work" shows: tasks 1 and 4
- Clear shows all 5 tasks
- Typing "gym" shows only task 3
- Typing "xyz" shows no results
- List updates in real-time (no button click needed)
```

---

### Test 5: Filtering Tasks

**Steps:**
```
1. Click "All Tasks" radio button
   Expected: All 5 tasks displayed

2. Click "Pending Tasks" radio button
   Expected: Tasks 1-5 (all pending)

3. Click "Completed Tasks" radio button
   Expected: No tasks shown

4. Back to "All Tasks"
```

---

### Test 6: Mark Task Complete

**Steps:**
```
1. Click task row 1 (Complete presentation)
2. Click "✅ Mark Complete" button
3. Verify success message
4. Observe status changes to "✅ Done"
5. Click "Completed Tasks" filter
   Expected: Task 1 now visible with Done status
```

---

### Test 7: Edit Task

**Steps:**
```
1. Click task row 2 (Buy groceries)
2. Click "✏️ Edit" button
3. Change title to: "Buy groceries and cook dinner"
4. Change priority to: High
5. Click "Update"
```

**Expected Output:**
```
Dialog closes
Success message shown
Task 2 updated in list
New title and priority reflected
```

---

### Test 8: View Task Details

**Steps:**
```
1. Double-click task row 3 (Gym session)
2. Details dialog appears with:
   - ID: 3
   - Full title
   - Description (if any)
   - Category, Priority
   - Status
   - Created date/time
```

---

### Test 9: Delete Task

**Steps:**
```
1. Click task row 4 (Review code)
2. Click "🗑️ Delete" button
3. Confirmation dialog: "Are you sure?"
4. Click "Yes"
```

**Expected Output:**
```
Task removed from list
Success message shown
Total task count decreases
```

---

### Test 10: View Statistics

**Steps:**
```
1. Click "📊 Statistics" button
2. Dialog shows:
   - Total Tasks: 4 (one was deleted)
   - Completed: 1
   - Pending: 3
   - Completion Rate: 25.0%
```

---

### Test 11: Search + Filter Combination

**Steps:**
```
1. Type "work" in search box
2. Click "Pending Tasks" filter
   Expected: No results (task 1 done, task 4 deleted)

3. Clear search, add new "work" task
   Task 6: "Team meeting" | Work | High

4. Search "work" + "Pending Tasks"
   Expected: Shows new task 6
```

---

### Test 12: Double-Click Complete

**Steps:**
```
1. Double-click task 5 (Read documentation)
2. Details window opens showing all info
3. Close window
```

---

### Test 13: Status Bar Updates

**Steps:**
```
1. Perform any operation
2. Check status bar at bottom
   - Shows: "Total: X | Displayed: Y"
   - Shows operation success messages
```

---

### Test 14: Data Persistence (GUI)

**Steps:**
```
1. Add several tasks
2. Close application window
3. Run: python todo_gui.py (restart)
4. Verify all tasks reload with exact properties
```

---

## Part 3: Cross-Version Testing

### Test 1: Data Compatibility

**Steps:**
```
1. Create tasks in CLI version
2. Switch to GUI version
3. Verify same tasks appear
4. Verify properties match
```

---

### Test 2: Data Consistency

**Steps:**
```
1. Add task in CLI: "CLI Task" | Work | High
2. Mark complete in CLI
3. Open GUI version
4. Verify task shows as completed with Done status
5. Add task in GUI: "GUI Task" | Personal | Low
6. Switch to CLI
7. Verify both tasks present with correct status
```

---

### Test 3: Concurrent Usage

**Steps:**
```
1. Run CLI version (don't exit)
2. In another terminal, run GUI version
3. Add task in CLI
4. Add task in GUI (may override if not handled)
5. Close one application
6. Check other application
```

**Note:** Current version may have conflicts with concurrent access. Sequential usage is recommended.

---

## Performance Testing

### Test 1: Large Dataset

**Steps:**
```
1. Programmatically add 100+ tasks to tasks.json
2. Launch GUI version
3. Verify loads without freezing
4. Test scrolling through list
5. Test search with many results
```

---

### Test 2: Search Performance

**Steps:**
```
1. With 50+ tasks loaded
2. Type rapidly in search box
3. Verify responsive results
```

---

## Edge Case Testing

### Test 1: Empty Application

**Steps:**
```
1. Delete tasks.json
2. Launch application
3. View empty state
4. Try to view/edit/delete (should show "no tasks")
```

---

### Test 2: Invalid JSON

**Steps:**
```
1. Corrupt tasks.json (remove closing bracket)
2. Launch application
3. Verify app still works (JSON error caught)
4. Add new task
5. Verify tasks.json is fixed and valid
```

---

### Test 3: Special Characters

**Steps:**
```
1. Add task with special characters:
   - Title: "Fix @#$% bug & deploy!"
   - Description: "Use "quotes" and 'apostrophes'"
   - Category: "Test/Verify"
2. Verify saved and loaded correctly
3. Verify displays correctly in UI
```

---

### Test 4: Very Long Text

**Steps:**
```
1. Add task with very long title (100+ chars)
2. Add task with lengthy description (500+ chars)
3. Verify no crashes
4. Verify text wraps/truncates appropriately
```

---

## Automated Test Checklist

Use this to systematically verify all features:

### CLI Features
- [ ] Add task with all properties
- [ ] Add task with minimal properties
- [ ] View all tasks
- [ ] View pending tasks
- [ ] View completed tasks
- [ ] Search by title
- [ ] Search by description
- [ ] Update task
- [ ] Delete task (confirm yes)
- [ ] Delete task (confirm no)
- [ ] Mark complete
- [ ] Mark pending
- [ ] View statistics
- [ ] Handle invalid menu input
- [ ] Handle invalid task ID
- [ ] Handle empty task title
- [ ] Exit safely

### GUI Features
- [ ] Launch window
- [ ] Add task dialog
- [ ] Edit task dialog
- [ ] Delete task confirmation
- [ ] Mark complete
- [ ] Mark pending
- [ ] Double-click task details
- [ ] Search in real-time
- [ ] Filter by status
- [ ] Combined search + filter
- [ ] Statistics popup
- [ ] Treeview scrolling
- [ ] Column resize
- [ ] Status bar updates
- [ ] Persistence across restarts

---

## Success Criteria

✅ All tests pass  
✅ No crashes or exceptions  
✅ Data persists correctly  
✅ User feedback is clear  
✅ Error messages are helpful  
✅ Both versions work independently  
✅ Data transfers between versions  
✅ Special characters handled  
✅ Long text doesn't break UI  
✅ Performance acceptable with 50+ tasks  

---

## Troubleshooting During Testing

### Issue: Window won't open
**Solution:** Verify Tkinter installed: `python -m tkinter`

### Issue: Tasks not saving
**Solution:** Check file permissions, ensure proper exit

### Issue: Search not working
**Solution:** Try clearing search box and re-entering

### Issue: GUI not responding
**Solution:** Close window and restart

---

**All tests completed! Your To-Do List Application is ready for production use. 🚀**
