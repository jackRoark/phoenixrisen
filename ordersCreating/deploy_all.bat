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

:: Deploy gcf--append-either in a new elevated window
echo [1/3] Starting deployment for gcf--append-either...
start "Deploy gcf--append-either" powershell -Command "Start-Process cmd -ArgumentList '/c title gcf--append-either & gcloud functions deploy gcf--append-either --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_appendEither --source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_appendEither & echo. & echo [✓] Deployment complete for gcf--append-either & pause' -Verb RunAs"
echo.

:: Deploy gcf--place-order-loop in a new elevated window
echo [2/3] Starting deployment for gcf--place-order-loop...
start "Deploy gcf--place-order-loop" powershell -Command "Start-Process cmd -ArgumentList '/c title gcf--place-order-loop & gcloud functions deploy gcf--place-order-loop --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_placeOrderLoop --source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_placeOrderLoop & echo. & echo [✓] Deployment complete for gcf--place-order-loop & pause' -Verb RunAs"
echo.

:: Deploy gcf--alert-receive in a new elevated window
echo [3/3] Starting deployment for gcf--alert-receive...
start "Deploy gcf--alert-receive" powershell -Command "Start-Process cmd -ArgumentList '/c title gcf--alert-receive & gcloud functions deploy gcf--alert-receive --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn__alert_receive --source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_alertReceive & echo. & echo [✓] Deployment complete for gcf--alert-receive & pause' -Verb RunAs"
echo.

:: Deploy fn_receiveTriggered in a new elevated window
echo [4/4] Starting deployment for fn_receiveTriggered...
start "Deploy fn_receiveTriggered" powershell -Command "Start-Process cmd -ArgumentList '/c title fn_receiveTriggered & firebase deploy --only functions:fn_receiveTriggered --project pid--mothers-day --config D:\_\gitRepos\phoenixRisen\ordersCreating\firebase-projects\fp_receiveTriggered\firebase.json & title fn_receiveTriggered & echo. & echo [✓] Deployment complete for fn_receiveTriggered & pause' -Verb RunAs"
echo.

echo [✓] All deployment commands started in separate elevated windows.
pause
