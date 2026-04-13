@echo off
echo.
echo Initializing Git repository and pushing to GitHub...
echo.

cd /d "%~dp0"

git init
git add .
git commit -m "Initial commit with AI API Integrations"
git branch -M main
git remote add origin https://github.com/Ganesh-V-01/API_Assignment.git
git push -u origin main

echo.
echo All done! Check your GitHub repository.
echo Press any key to exit...
pause
