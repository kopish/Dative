@echo off
setlocal

REM Build one-file exe for CLI
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install .
pyinstaller --onefile --name ukname-declensor --add-data "rules;rules" -p src src\ukname_declensor\cli.py

if %ERRORLEVEL% NEQ 0 (
	echo Build failed
	exit /b 1
)

echo Build complete. See dist\ukname-declensor.exe
endlocal

