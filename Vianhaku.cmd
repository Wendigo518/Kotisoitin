@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Kotisoitin 3.1.1
"%~dp0app\python.exe" -B -u "%~dp0app\soitin.py"
pause
