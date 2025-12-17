@echo off
echo Installing Urdu-German Translation Application dependencies...

pip install -r requirements.txt

if %ERRORLEVEL% EQU 0 (
    echo.
    echo Installation completed successfully!
    echo Run 'python main.py' to start the application.
    echo.
    pause
) else (
    echo.
    echo Installation failed. Trying alternative googletrans version...
    pip install googletrans==3.1.0a0
    if %ERRORLEVEL% EQU 0 (
        echo Alternative installation successful!
        echo Run 'python main.py' to start the application.
    ) else (
        echo Installation failed. Please check the error messages above.
    )
    echo.
    pause
)