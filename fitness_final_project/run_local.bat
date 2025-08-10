@echo off
    setlocal
    cd backend
    if not exist venv (
        python -m venv venv
    )
    call venv\Scripts\activate
    pip install -r requirements.txt
    if not exist fitness.db (
        echo Seeding database...
        python seed_data.py
    )
    start "Backend" cmd /k "python app.py"
    cd ..\frontend
    call npm install
    start "Frontend" cmd /k "npm run dev"
    endlocal
