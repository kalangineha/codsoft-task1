@echo off
REM Python To-Do List Application Launcher
REM This batch file helps you easily launch either version

cls
color 0A
echo.
echo ================================================================
echo                  Python To-Do List Application
echo                        Version 1.0
echo ================================================================
echo.
echo Which version would you like to run?
echo.
echo  1) CLI Version (Command-line interface)
echo  2) GUI Version (Graphical interface with Tkinter)
echo  3) View Documentation
echo  4) Load Sample Tasks
echo  5) Exit
echo.
echo ================================================================

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Starting CLI Version...
    echo.
    python todo_app.py
    if errorlevel 1 (
        echo.
        echo Error: Make sure Python is installed and in your PATH
        pause
    )
) else if "%choice%"=="2" (
    echo.
    echo Starting GUI Version...
    echo.
    python todo_gui.py
    if errorlevel 1 (
        echo.
        echo Error: Make sure Python and Tkinter are installed
        pause
    )
) else if "%choice%"=="3" (
    echo.
    echo Opening documentation...
    start notepad README.md
) else if "%choice%"=="4" (
    echo.
    echo Loading sample tasks...
    if exist tasks_sample.json (
        copy tasks_sample.json tasks.json
        echo Sample tasks loaded! Run the application to view them.
    ) else (
        echo Error: tasks_sample.json not found
    )
    pause
) else if "%choice%"=="5" (
    echo Goodbye!
    exit /b 0
) else (
    echo Invalid choice!
    pause
    goto menu
)
