
from datetime import datetime as dt, timezone

str_startDate0 = '2022-09-01 00:00:00+00'#2022-10-08T05:30:00.000Z			129 #this should be the UTC time you want to start...
# ep_startDate0  = int(dt.strptime(str_startDate0,'%y.%m.%d %H:%M:%S.%f').timestamp() * 1000)  
# ...so you gotta do this instead cuz the .timestamp() assume that your naive datetime 
# object is in local timezone. see SO 8777753
print(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00').timestamp())
ep_startDate0 = int(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00').replace(tzinfo=timezone.utc).timestamp() * 1000)  
ep_startDate9 = int(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00').timestamp() * 1000)  
# ep_endDate    = int(dt.now().timestamp() * 1000)
ep_endDate    = int(dt.now().replace(tzinfo=timezone.utc).timestamp() * 1000)
ep_endDate9   = int(dt.now().timestamp() * 1000)
ep_endDate8   = int(dt.utcnow().timestamp() * 1000)


print('str_startDate0                 ', str_startDate0)
print('ep_startDate0::back5', ep_startDate0,  dt.fromtimestamp(ep_startDate0/1000))
print('ep_startDate9:::::::', ep_startDate9,  dt.fromtimestamp(ep_startDate9/1000))
print('ep_endDate:::::back5', ep_endDate,  dt.fromtimestamp(ep_endDate/1000))
print('ep_endDate9::::::now', ep_endDate9, dt.fromtimestamp(ep_endDate9/1000))
print('ep_endDate8:::nowUtc', ep_endDate8, dt.fromtimestamp(ep_endDate8/1000))
