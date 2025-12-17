@echo off
echo Starting Urdu-German Translation Application...
echo.

python main.py

if %ERRORLEVEL% EQU 0 (
    echo Application closed successfully.
) else (
    echo There was an error running the application.
    echo Make sure you have installed all requirements:
    echo pip install -r requirements.txt
)

echo.
pause