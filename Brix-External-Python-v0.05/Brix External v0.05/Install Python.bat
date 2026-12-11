@echo off
echo [*] Architectuur controleren...

if /I NOT "%PROCESSOR_ARCHITECTURE%"=="AMD64" (
    echo [!] Geen 64-bit systeem gedetecteerd.
    pause
    exit /b
)

echo [+] 64-bit systeem OK! Python wordt gedownload...
set "URL=https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe"
set "DEST=%USERPROFILE%\Downloads\python-installer.exe"
set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"

curl -L "%URL%" -o "%DEST%"

if not exist "%DEST%" (
    echo [!] Download mislukt. Check je internet of firewall.
    pause
    exit /b
)

echo [+] Gelukt! Python wordt geinstalleerd, even geduld...
start /wait "" "%DEST%" /passive InstallAllUsers=0 PrependPath=1 Include_pip=1 Include_tcltk=1

echo [*] pymem wordt geinstalleerd...
if exist "%PYEXE%" (
    "%PYEXE%" -m pip install pymem
) else (
    python -m pip install pymem
)

if %ERRORLEVEL% EQU 0 (
    echo [+] Klaar! Python en pymem zijn geinstalleerd.
) else (
    echo [!] pymem installeren mislukt. Probeer later handmatig: pip install pymem
)
pause