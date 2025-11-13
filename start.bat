@echo off
REM Script per avviare il Web Scraper Dashboard su Windows

echo ========================================
echo    Web Scraper Dashboard - Avvio
echo ========================================
echo.

REM Controlla se Docker è installato
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker non e' installato!
    echo Scaricalo da: https://www.docker.com/
    pause
    exit /b 1
)

echo [OK] Docker trovato
echo.

REM Crea directory se non esistono
if not exist "results" mkdir results
if not exist "configs" mkdir configs

echo [INFO] Building Docker image...
docker-compose build

echo.
echo [INFO] Avvio container...
docker-compose up -d

echo.
echo ========================================
echo   Web Scraper Dashboard avviato!
echo ========================================
echo.
echo Accedi a: http://localhost:8501
echo.
echo Comandi utili:
echo   - Visualizza logs:  docker-compose logs -f
echo   - Ferma servizio:   docker-compose down
echo   - Riavvia:          docker-compose restart
echo.
pause