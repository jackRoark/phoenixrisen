import datetime

backTo_minutes = 1609545600         
backTo_seconds = 1609545600                #10-digit means it's in seconds
backTo_milli   = 1704284045806       / 1e3 #13-digit means it's in milli 
backTo_micro   = 1655403312123456    / 1e6 #
backTo_nano    = 1704284194646048267 / 1e9
parsed_min = datetime.datetime.fromtimestamp(backTo_minutes)
parsed_sec = datetime.datetime.fromtimestamp(backTo_seconds)
parsed_mil = datetime.datetime.fromtimestamp(backTo_milli  )
parsed_mic = datetime.datetime.fromtimestamp(backTo_micro  )
parsed_nan = datetime.datetime.fromtimestamp(backTo_nano   )
backTo_minutes = parsed_min.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_seconds = parsed_sec.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_milli   = parsed_mil.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_micro   = parsed_mic.strftime('%Y.%m.%d %H:%M:%S.%f')
backTo_nano    = parsed_nan.strftime('%Y.%m.%d %H:%M:%S.%f')

backTo_milli
# backTo_seconds
parsed_mil
print(backTo_milli)