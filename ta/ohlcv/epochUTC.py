# this was a scratch I did during kline_kucoinfutures.py

# timezone.utc - **formatted to epoch****------------------------------------
from datetime import datetime, timezone

# turn it into epoch and don't covert to local timezone; keep it utc as I'm intending
#     gotta add the replace cuz the .timestamp() assumes that your naive datetime object is in local timezone. see SO 8777753
#     strptime returns a datetime object which has tzinfo attribute. replace it with desired timezone SO 3305413
formatted_to_epoch = int(datetime.strptime('2023-04-21 23:55:12+00:00','%Y-%m-%d %H:%M:%S+00:00').replace(tzinfo=timezone.utc).timestamp())  
print('formatted_to_epoch:::', formatted_to_epoch) 

# timezone.utc - **epoch to formatted**---------------------------------------
epoch_to_formatted = datetime.fromtimestamp(1682368053.371796, tz=timezone.utc)
print('epoch_to_formatted:::', epoch_to_formatted)
# custom format, but no timezone (old school)
epoch_to_formaMORE = datetime.fromtimestamp(1682368053.371796, tz=timezone.utc).strftime('%Y|%m|%d %H~%M~%S.%f')
print('epoch_to_formaMORE:::', epoch_to_formaMORE)

# timezone.utc - **now to formatted**-----------------------------------------
now_to_formatted = datetime.now(timezone.utc) 
print('now_to_formatted:::', now_to_formatted)

# dt_now = datetime.now(tz=timezone.utc)

# timezone.utc - **now to epoch**---------------------------------------------
now_to_epochSec = datetime.now(timezone.utc).timestamp()
print('now_to_epochSec:::', now_to_epochSec)
print('now_to_epochSec:::::', int(now_to_epochSec))
now_to_epochMilli = int(datetime.now(timezone.utc).timestamp() * 1e3)
print('now_to_epochMilli:::', now_to_epochMilli)
# :2023.04.21 23:55:00.000000
# :2023.04.20 02:45:00.000000
#           1 21:10
# 21/60 
#           21*12+2+24*12=