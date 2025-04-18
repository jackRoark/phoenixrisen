@REM curl -X POST https://REGION-PROJECT_ID.cloudfunctions.net/save_hourly_data  ^
curl -X POST http://192.168.1.65:8081 ^
-H "Content-Type: application/json" ^
-d "{""name"": ""Alice"", ""value"": ""Order123"", ""timestamp"": ""2023-01-01 01""}"
@REM curl -X POST https://REGION-PROJECT_ID.cloudfunctions.net/get_hourly_data \
curl -X POST http://192.168.1.65:8082 ^
-H "Content-Type: application/json" ^
-d "{""timestamp"": ""2023-01-01 01""}"


