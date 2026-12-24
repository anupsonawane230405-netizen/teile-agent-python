@echo off
cd /d "%~dp0"
if exist .venv\ready.txt goto run
echo First start: installing. This can take a few minutes.
py -3.12 -m venv .venv 2>nul || python -m venv .venv
if errorlevel 1 goto error
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto error
echo ok> .venv\ready.txt
:run
echo Teile-Agent is starting. Keep this window open. Close it to stop.
.venv\Scripts\python.exe -m streamlit run app.py --server.showEmailPrompt false --server.address localhost
if errorlevel 1 goto error
exit /b
:error
echo.
echo Something went wrong. Copy the text above.
pause
