@echo off
:: Check for admin privileges
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo.
    echo [!] This script requires administrator privileges.
    echo [>] Prompting for elevation...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

echo.
echo [✓] Running as Administrator
echo.

:: Deploy gcf--pSAR in a new elevated window
echo [1/3] Starting deployment for gcf--pSAR...
start "Deploy gcf--pSAR" powershell -Command "Start-Process cmd -ArgumentList '/c title gcf--pSAR & gcloud functions deploy gcf--pSAR --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_pSAR_openClose --source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_pSAR & echo. & echo [✓] Deployment complete for gcf--pSAR & pause' -Verb RunAs"
echo.