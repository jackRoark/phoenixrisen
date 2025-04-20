from datetime import datetime, timedelta

more = f'''NOT textPayload="Default STARTUP TCP probe succeeded after 1 attempt for container \\"worker\\" on port 8080."
(resource.labels.function_name:"*" OR resource.labels.service_name:"*")'''

hoursBack = 24  # Change this value to adjust how many hours back you want

print(f'\ntimestamp > "{(datetime.utcnow() - timedelta(hours=hoursBack)).strftime("%Y-%m-%dT%H:%M:%S.000000Z")}"\n{more}')

