@echo off
REM One-line script runner for Windows
REM Usage: run.bat [command]

if "%1"=="" goto help
if "%1"=="help" goto help
if "%1"=="-h" goto help
if "%1"=="--help" goto help

REM Brawl Stars Bot commands
if "%1"=="main" goto main
if "%1"=="bot" goto main
if "%1"=="start" goto main
if "%1"=="cuda" goto cuda
if "%1"=="gpu" goto cuda
if "%1"=="detect" goto detect
if "%1"=="detection" goto detect
if "%1"=="test" goto detect
if "%1"=="hsf" goto hsf
if "%1"=="height" goto hsf

REM Roblox UTD Bot commands
if "%1"=="utd" goto utd
if "%1"=="tower" goto utd
if "%1"=="utd-start" goto utd-start
if "%1"=="launcher" goto utd-start
if "%1"=="utd-pos" goto utd-pos
if "%1"=="positions" goto utd-pos
if "%1"=="utd-test" goto utd-test
if "%1"=="test-utd" goto utd-test

REM Utility commands
if "%1"=="install" goto install
if "%1"=="install-utd" goto install-utd
if "%1"=="clean" goto clean

echo Unknown command: %1
echo Run "run.bat help" to see available commands
goto end

:help
echo ======================================================================
echo Python Bot Scripts - Windows Batch Runner
echo ======================================================================
echo.
echo Usage: run.bat [command]
echo.
echo Brawl Stars Bot:
echo   main, bot, start      - Run main Brawl Stars bot
echo   detect, detection     - Run detection test
echo   hsf, height           - Run height scale factor finder
echo   cuda, gpu             - Test CUDA/GPU availability
echo.
echo Roblox UTD Bot:
echo   utd, tower            - Run Roblox UTD autofarm bot
echo   utd-start, launcher   - Run UTD bot launcher menu
echo   utd-pos, positions    - Run UTD position finder tool
echo   utd-test, test-utd    - Test UTD bot dependencies
echo.
echo Utilities:
echo   install               - Install Brawl Stars bot dependencies
echo   install-utd           - Install UTD bot dependencies
echo   clean                 - Clean up temporary files
echo.
echo Examples:
echo   run.bat main          - Start the main bot
echo   run.bat utd           - Start UTD autofarm
echo   run.bat test          - Run detection test
echo ======================================================================
goto end

:main
python main.py
goto end

:cuda
python cuda_test.py
goto end

:detect
python detection_test.py
goto end

:hsf
python hsf_finder.py
goto end

:utd
python roblox_utd_autofarm.py
goto end

:utd-start
python start_utd_bot.py
goto end

:utd-pos
python utd_position_finder.py
goto end

:utd-test
python utd_test.py
goto end

:install
echo Installing Brawl Stars bot dependencies...
pip install -r requirements.txt
goto end

:install-utd
echo Installing UTD bot dependencies...
pip install -r utd_requirements.txt
goto end

:clean
echo Cleaning up temporary files...
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"
del /s /q *.pyc 2>nul
del /s /q *.pyo 2>nul
echo Clean complete!
goto end

:end
