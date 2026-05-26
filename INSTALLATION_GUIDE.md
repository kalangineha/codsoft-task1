# 📥 Installation Guide - Python To-Do List Application

## Prerequisites Checklist

Before you start, verify you have:
- ✅ Windows 7 or higher
- ✅ Internet connection (for downloading Python if needed)
- ✅ Administrator access (to install Python)

---

## Step 1: Install Python

### Option A: Check if Python is Already Installed

1. **Open Command Prompt:**
   - Press `Win + R`
   - Type: `cmd`
   - Press Enter

2. **Check Python version:**
   ```bash
   python --version
   ```

3. **Expected Output:**
   ```
   Python 3.8.0
   (or any version 3.6+)
   ```

   ✅ If you see version 3.6 or higher, **skip to Step 2**
   ❌ If you see "python is not recognized", continue to Option B

### Option B: Download and Install Python

1. **Visit Python Website:**
   - Go to: https://www.python.org/downloads/
   - Click: "Download Python 3.x.x" (latest version)

2. **Run the Installer:**
   - Double-click the downloaded `.exe` file
   - **IMPORTANT:** Check the box: "Add Python to PATH"
   - Click: "Install Now"

3. **Wait for Installation:**
   - Installation usually takes 2-5 minutes

4. **Verify Installation:**
   - Open new Command Prompt
   - Type: `python --version`
   - Should show version number ✅

5. **Verify pip (Package Manager):**
   ```bash
   pip --version
   ```
   - Should show pip version ✅

---

## Step 2: Verify Tkinter Installation (for GUI version)

### Check Tkinter:

1. **Open Command Prompt**

2. **Run:**
   ```bash
   python -m tkinter
   ```

3. **Expected Result:**
   - Small window appears with demo interface ✅

4. **If Tkinter window appears:**
   - Close it
   - Tkinter is installed ✅
   - Skip to Step 3

5. **If Error or no window appears:**
   - You need to install Tkinter
   - It's usually included with Python
   - Reinstall Python with "tcl/tk and IDLE" option checked

---

## Step 3: Download the To-Do List Application

### Option A: Download ZIP File

1. **If you have a ZIP file:**
   - Right-click the file
   - Select: "Extract All"
   - Choose location: `C:\Users\YourUsername\`
   - Click: "Extract"

### Option B: Clone from Source

1. **If you have Git installed:**
   ```bash
   git clone <repository-url>
   cd codsoft1
   ```

### Option C: Manual Download

1. **Create folder:**
   - Go to: `C:\Users\YourUsername\`
   - Right-click → New → Folder
   - Name: `codsoft1`

2. **Download files:**
   - Get all `.py` files
   - Place in `C:\Users\YourUsername\codsoft1\`

---

## Step 4: Navigate to Application Folder

1. **Open File Explorer:**
   - Press `Win + E`

2. **Navigate to:**
   ```
   C:\Users\YourUsername\codsoft1\
   ```
   (Replace "YourUsername" with your Windows username)

3. **Verify you see:**
   - `todo_app.py`
   - `todo_gui.py`
   - `README.md`
   - And other files

---

## Step 5: Run the Application

### Method 1: Using Batch File (Easiest)

1. **In the `codsoft1` folder, find:**
   - `launch.bat`

2. **Double-click it:**
   - A menu appears
   - Choose option 1 (CLI) or 2 (GUI)

### Method 2: Using Command Prompt

1. **Open Command Prompt:**
   - Press `Win + R`
   - Type: `cmd`
   - Press Enter

2. **Navigate to folder:**
   ```bash
   cd C:\Users\YourUsername\codsoft1
   ```

3. **Run CLI version:**
   ```bash
   python todo_app.py
   ```

   **OR Run GUI version:**
   ```bash
   python todo_gui.py
   ```

### Method 3: From File Explorer

1. **In File Explorer, hold `Shift` and right-click:**
   - Select: "Open PowerShell window here"

2. **Type:**
   ```bash
   python todo_app.py     # for CLI
   python todo_gui.py     # for GUI
   ```

---

## Step 6: Test the Installation

### CLI Version Test:

1. **Application started?**
   - Should show menu with 12 options ✅

2. **Add a test task:**
   - Choose: 1
   - Title: "Test Task"
   - Press Enter through other options
   - Should see: ✅ Task added

3. **View task:**
   - Choose: 2
   - Should show your task in a table ✅

4. **Exit:**
   - Choose: 12
   - Should close cleanly ✅

### GUI Version Test:

1. **Window opened?**
   - Should show task management interface ✅

2. **Click "➕ Add Task":**
   - Dialog should appear ✅

3. **Add test task:**
   - Title: "Test Task"
   - Click Save
   - Task should appear in list ✅

4. **Close window:**
   - Application should close ✅

---

## Troubleshooting Installation

### Issue: "python is not recognized"

**Solution:**
1. Reinstall Python
2. Make sure "Add Python to PATH" is checked
3. Restart Command Prompt after installing

**Verify:**
```bash
python --version
```

### Issue: Tkinter window doesn't appear

**Solution:**
1. Python installed but Tkinter missing
2. Reinstall Python
3. Choose custom installation
4. Check: "tcl/tk and IDLE"

**Verify:**
```bash
python -m tkinter
```

### Issue: "No such file or directory"

**Solution:**
1. Make sure you're in the correct folder
2. Use full path:
   ```bash
   C:\Users\YourUsername\codsoft1\
   ```
3. Verify files are there

### Issue: Permission Denied

**Solution:**
1. Right-click Command Prompt
2. Choose: "Run as administrator"
3. Navigate and run again

### Issue: Module not found (tkinter)

**Solution:**
- This is for GUI version only
- CLI version works without it
- Either:
  - Use CLI version: `python todo_app.py`
  - Reinstall Python with Tkinter

---

## Setting Up File Associations (Optional)

### Run Python files with double-click:

1. **Right-click any `.py` file:**
   - Choose: "Open with"
   - Click: "Choose another app"
   - Scroll down and check: "Always use this app"
   - Select: "Python 3.x"
   - Click: "OK"

2. **Now you can double-click `.py` files to run them**

---

## Creating a Desktop Shortcut (Optional)

### For CLI Version:

1. **Create new file:**
   - Right-click desktop
   - Select: "New" → "Text Document"
   - Name: `Run_CLI.bat`

2. **Edit file (right-click → Edit):**
   ```batch
   @echo off
   cd C:\Users\YourUsername\codsoft1
   python todo_app.py
   pause
   ```

3. **Save and double-click to run**

### For GUI Version:

1. **Create new file:**
   - Right-click desktop
   - Select: "New" → "Text Document"
   - Name: `Run_GUI.bat`

2. **Edit file (right-click → Edit):**
   ```batch
   @echo off
   cd C:\Users\YourUsername\codsoft1
   python todo_gui.py
   ```

3. **Save and double-click to run**

---

## Uninstallation

### To Remove the Application:

1. **Delete folder:**
   - Open File Explorer
   - Navigate to `C:\Users\YourUsername\codsoft1\`
   - Right-click → Delete

2. **Keep your tasks:**
   - Before deleting, back up `tasks.json`
   - Copy to safe location

### To Uninstall Python:

1. **Open Settings:**
   - Windows + I

2. **Go to:**
   - "Apps" → "Apps & features"

3. **Find:**
   - "Python 3.x.x"

4. **Click:**
   - Uninstall

---

## Post-Installation Configuration

### First-Time Setup:

1. **Run application**
2. **Add 3-5 test tasks** to get familiar
3. **Try all features** (add, edit, delete, search, complete)
4. **Check statistics** to see progress tracking
5. **Read README.md** for advanced features

### Regular Usage:

1. **Create a schedule** for task review
2. **Back up tasks.json regularly** (copy to cloud or USB)
3. **Update priorities weekly** to stay organized
4. **Check completion rate** to track productivity

---

## System Requirements Verification

Run this in Command Prompt to verify everything is ready:

```batch
echo Checking Python...
python --version
echo.
echo Checking pip...
pip --version
echo.
echo Checking Tkinter...
python -m tkinter
echo.
echo All checks complete!
pause
```

---

## Quick Command Reference

| Task | Command |
|------|---------|
| Check Python version | `python --version` |
| Check pip version | `pip --version` |
| Test Tkinter | `python -m tkinter` |
| Run CLI app | `python todo_app.py` |
| Run GUI app | `python todo_gui.py` |
| Navigate folder | `cd C:\path\to\folder` |
| List files | `dir` |

---

## Getting Help

If you encounter issues:

1. **Check requirements:**
   - Python 3.6+ installed ✅
   - Tkinter available ✅
   - Files in correct folder ✅

2. **Read documentation:**
   - README.md - Full guide
   - QUICKSTART.md - Quick start
   - requirements.txt - Dependencies

3. **Verify installation:**
   - Run verification commands above
   - Check Command Prompt output

4. **Check file permissions:**
   - Right-click file → Properties
   - Verify you have read/write access

---

## Installation Complete! 🎉

You're now ready to use the Python To-Do List Application.

### Next Steps:
1. ✅ Run the application
2. ✅ Add your first task
3. ✅ Explore all features
4. ✅ Start managing tasks effectively

**Recommended:**
- Start with CLI version to learn features
- Switch to GUI version for daily use
- Back up tasks.json weekly

---

## System Information

This installation guide assumes:
- Windows 7 or later
- 64-bit or 32-bit version
- Standard user or administrator account
- No Python previously installed

If you have specific Windows version or Python setup questions, please refer to the main README.md file.

---

**Installation Guide Complete!**

**Ready to start?** Run:
```bash
python todo_app.py
```
or
```bash
python todo_gui.py
```

Enjoy organizing your tasks! 🚀
