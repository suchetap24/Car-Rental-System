@echo off

echo Starting backend...
cd backend
start cmd /k "call env\Scripts\activate && uvicorn app.main:app --reload"

echo Starting frontend...
cd ../frontend
start cmd /k "npm start"