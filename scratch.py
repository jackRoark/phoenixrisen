# from time.py
import datetime

backTo_minutes = 1609545600         
backTo_seconds = 1609545600                #10-digit means it's in seconds
backTo_milli   = 1705208400000       / 1e3 #13-digit means it's in milli 
backTo_micro   = 1655403312123456    / 1e6 #
backTo_nano    = 1704284194646048267 / 1e9
parsed_min = datetime.datetime.fromtimestamp(backTo_minutes)
parsed_sec = datetime.datetime.fromtimestamp(backTo_seconds)
parsed_mil = datetime.datetime.fromtimestamp(backTo_milli  )
print('parsed_mil:::', parsed_mil)
parsed_mic = datetime.datetime.fromtimestamp(backTo_micro  )
parsed_nan = datetime.datetime.fromtimestamp(backTo_nano   )
print('parsed_nan:::', parsed_nan)
backTo_minutes = parsed_min.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_seconds = parsed_sec.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_milli   = parsed_mil.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_micro   = parsed_mic.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_nano    = parsed_nan.strftime('%Y.%m.%d %H:%M:%S.%f')

backTo_milli
# backTo_seconds
parsed_mil
print('backTo_milli:::', backTo_milli)

# and final!
from datetime import datetime, timezone
str_startDate = "2024-01-14 00:00:00"

dt_startDate = strftime('%Y-%m-%d %H:%M:%S') # Python 3.7
print('dt_startDate:::', dt_startDate)
dt_nowDate   = datetime.now()
dt_utcDate   = datetime.utcnow()

print('asdf', dt_startDate, type(dt_startDate))
print('asdf', dt_nowDate, type(dt_nowDate))
print('asdf', dt_utcDate, type(dt_utcDate))

epoch_startDate = dt_startDate.timestamp()
epoch_nowDate   = dt_nowDate.timestamp()
epoch_utcDate   = dt_utcDate.timestamp() #end date in utc from now()

print(int(epoch_startDate), datetime.fromtimestamp(epoch_startDate))
print(int(epoch_nowDate  ), datetime.fromtimestamp(epoch_nowDate  ))
print(int(epoch_utcDate  ), datetime.fromtimestamp(epoch_utcDate  ))