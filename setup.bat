@echo off
echo ==========================================
echo    Table Tennis Price Compare - Setup
echo ==========================================

REM Check for Python
echo Checking Python environment...
where python >nul 2>&1
if %errorlevel% equ 0 (
    set PY=python
) else (
    where py >nul 2>&1
    if %errorlevel% equ 0 (
        set PY=py
    ) else (
        echo [ERROR] Python not found in PATH.
        exit /b 1
    )
)

echo Using Python command: %PY%

echo.
echo Checking/Creating Virtual Environment...
if not exist "venv" (
    echo Creating virtual environment 'venv'...
    %PY% -m venv venv
) else (
    echo Virtual environment 'venv' already exists.
)

echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Installing dependencies...
python -m pip install --upgrade pip
python -m pip install django janome requests beautifulsoup4

echo.
echo Initializing database...
python manage.py makemigrations core
python manage.py migrate

echo.
echo Seeding master data...
python manage.py seed_data

echo.
echo Running crawler (mock)...
python manage.py run_crawl

echo.
echo ==========================================
echo    Setup Complete!
echo ==========================================
echo.
echo To start the server:
echo 1. call venv\Scripts\activate
echo 2. python manage.py runserver
echo.
pause
