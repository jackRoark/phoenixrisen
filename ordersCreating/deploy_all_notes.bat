gcloud functions deploy gcf--append-either ^
--runtime python311 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_appendEither ^
--source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_appendEither

gcloud functions deploy gcf--place-order-loop ^
--runtime python311 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_placeOrderLoop ^
--source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_placeOrderLoop

gcloud functions deploy gcf--alert-receive ^
--runtime python311 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn__alert_receive ^
--source=D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_alertReceive

@echo off
:: Batch script to deploy 3 Google Cloud Functions in separate admin windows

:: Function 1
start "" powershell -Command "Start-Process cmd -ArgumentList '/c gcloud functions deploy gcf--append-either --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_appendEither' -Verb RunAs"

:: Function 2
start "" powershell -Command "Start-Process cmd -ArgumentList '/c gcloud functions deploy gcf--place-order-loop --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_placeOrderLoop' -Verb RunAs"

:: Function 3
start "" powershell -Command "Start-Process cmd -ArgumentList '/c gcloud functions deploy gcf--alert-receive --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn__alert_receive' -Verb RunAs"


@echo off
echo Deploying gcf--append-either in a new window...
start "" /wait cmd /c "powershell -Command \"Start-Process cmd -ArgumentList '/c gcloud functions deploy gcf--append-either --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_appendEither' -Verb RunAs\""

echo Deploying gcf--place-order-loop in a new window...
start "" /wait cmd /c "powershell -Command \"Start-Process cmd -ArgumentList '/c gcloud functions deploy gcf--place-order-loop --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn_placeOrderLoop' -Verb RunAs\""

echo Deploying gcf--alert-receive in a new window...
start "" /wait cmd /c "powershell -Command \"Start-Process cmd -ArgumentList '/c gcloud functions deploy gcf--alert-receive --runtime python311 --trigger-http --allow-unauthenticated --entry-point=fn__alert_receive' -Verb RunAs\""

echo All deployments initiated.  Check individual windows for progress.
pause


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

:: Deploy gcf--append-either
echo [1/3] Deploying gcf--append-either...
gcloud functions deploy gcf--append-either ^
    --runtime python311 ^
    --trigger-http ^
    --allow-unauthenticated ^
    --entry-point=fn_appendEither
echo.

:: Deploy gcf--place-order-loop
echo [2/3] Deploying gcf--place-order-loop...
gcloud functions deploy gcf--place-order-loop ^
    --runtime python311 ^
    --trigger-http ^
    --allow-unauthenticated ^
    --entry-point=fn_placeOrderLoop
echo.

:: Deploy gcf--alert-receive
echo [3/3] Deploying gcf--alert-receive...
gcloud functions deploy gcf--alert-receive ^
    --runtime python311 ^
    --trigger-http ^
    --allow-unauthenticated ^
    --entry-point=fn__alert_receive
echo.

echo [✓] All deployments complete.
pause
