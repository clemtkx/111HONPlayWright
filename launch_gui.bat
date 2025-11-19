@echo off
REM Launch the NHS Emergency Prescription GUI
REM Navigate to parent directory where .venv is located

cd /d %~dp0..

REM Run the GUI using the virtual environment
.venv\Scripts\python 001PlayWrightHON\111_Triage_gui.py

pause
