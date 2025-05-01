from datetime import datetime, timedelta

more = f'''((
-textPayload="Default STARTUP TCP probe succeeded after 1 attempt for container \\"worker\\" on port 8080."
-protoPayload.@type: "type.googleapis.com/google.cloud.audit.AuditLog"
-httpRequest.requestUrl:"*"
resource.labels.service_name:"*") 
OR 
(
severity>"NOTICE"
AND
-httpRequest.requestUrl:"*"
))'''

hoursBack = 10/60  # Change this value to adjust how many hours back you want

print(f'\ntimestamp > "{(datetime.utcnow() - timedelta(hours=hoursBack)).strftime("%Y-%m-%dT%H:%M:%S.000000Z")}"\n{more}')

