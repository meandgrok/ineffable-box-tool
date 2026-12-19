@echo off
rem ineffable-box - Deck Host window (needs ROM DECK / rom-deck-surface)
cd /d "%~dp0prod"
python run-in-deck-host.py
if errorlevel 1 pause
