import datetime, time
spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M_%S_%f_utc')
spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
spacetime = datetime.datetime.utcnow()
# print("waiting...")
# time.sleep(3)
print(time.time())
print(int(time.time()*1000))
print((time.time())*1000)
print(int(time.time()*1000))
print((int(time.time()))*1000)
print(int((time.time())*1000))
# quit()
# from datetime import datetime
# space = datetime.utcnow().isoformat(sep=' ', timespec='milliseconds')
# print(space)
print('------------------------')
space = datetime.datetime.utcnow().timestamp()
print(space)
space = int(datetime.datetime.utcnow().timestamp())*1000
print(space)
space = int((datetime.datetime.utcnow().timestamp()))*1000
print(space)

# len = 10
# seconds

# len = 13
# milliseconds 
utc_epoch_in_milliseconds = int(datetime.datetime.utcnow().timestamp()*1000)
print("utc_epoch_in_milliseconds:::", utc_epoch_in_milliseconds)

import calendar, time, datetime
import pandas as pd
from tabulate import tabulate
# from IPython.display import display

pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
pd.set_option('display.colheader_justify', 'left')


spacetime_minutes = '2022.06.16 14:15'
spacetime_seconds = '2022.06.16 14:15:12'
spacetime_milli   = '2022.06.16 14:15:12.123'
spacetime_micro   = '2022.06.16 14:15:12.123456'
spacetime_nano    = '2022.06.16 14:15:12.123456789'

format_spacetime_minutes = '%Y.%m.%d %H:%M'
format_spacetime_seconds = '%Y.%m.%d %H:%M:%S'
format_spacetime_milli   = '%Y.%m.%d %H:%M:%S.%f'
format_spacetime_micro   = '%Y.%m.%d %H:%M:%S.%f'
format_spacetime_nano    = '%Y.%m.%d %H:%M:%S.%f'

# minutes = calendar.timegm(time.strptime(spacetime_minutes,format_spacetime_minutes))
# seconds = calendar.timegm(time.strptime(spacetime_seconds,format_spacetime_seconds))
# milli   = calendar.timegm(time.strptime(spacetime_milli  ,format_spacetime_milli  ))
# micro   = calendar.timegm(time.strptime(spacetime_micro  ,format_spacetime_micro  ))
# nano    = "poo"#calendar.timegm(time.strptime(spacetime_nano   ,format_spacetime_nano   ))

dt_minutes = datetime.datetime.strptime(spacetime_minutes,format_spacetime_minutes)
dt_seconds = datetime.datetime.strptime(spacetime_seconds,format_spacetime_seconds)
dt_milli   = datetime.datetime.strptime(spacetime_milli  ,format_spacetime_milli  )
dt_micro   = datetime.datetime.strptime(spacetime_micro  ,format_spacetime_micro  )
dt_nano    = "n/a"#calendar.timegm(time.strptime(spacetime_nano   ,format_spacetime_nano   ))

minutes_epoch = int(dt_minutes.timestamp()                     )
seconds_epoch = int(dt_seconds.timestamp()                     )
milli_epoch   = int(  dt_milli.timestamp() * 1000              )       
micro_epoch   = int(  dt_micro.timestamp() * 1000 * 1000       )              
nano_epoch    = int(  dt_micro.timestamp() * 1000 * 1000 * 1000)

# backTo
backTo_minutes = 1655403300         
backTo_seconds = 1655403312         
backTo_milli   = 1655403312123       / 1e3 
backTo_micro   = 1655403312123456    / 1e6
backTo_nano    = 1655403312123456000 / 1e9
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

df_times = pd.DataFrame(columns=[
	'title',
	'spacetime',
	'format',
	'datetime',
	'epoch',
	'len',
	'backToSpacetime'
	 ])

df_times.loc[0] =['minutes', spacetime_minutes, format_spacetime_minutes, dt_minutes, minutes_epoch, len(str(minutes_epoch)), backTo_minutes]
df_times.loc[1] =['seconds', spacetime_seconds, format_spacetime_seconds, dt_seconds, seconds_epoch, len(str(seconds_epoch)), backTo_seconds]
df_times.loc[2] =['milli  ', spacetime_milli  , format_spacetime_milli  , dt_milli  , milli_epoch  , len(str(milli_epoch  )), backTo_milli  ]
df_times.loc[3] =['micro  ', spacetime_micro  , format_spacetime_micro  , dt_micro  , micro_epoch  , len(str(micro_epoch  )), backTo_micro  ]
df_times.loc[4] =['nano   ', spacetime_nano   , format_spacetime_nano   , dt_nano   , nano_epoch   , len(str(nano_epoch   )), backTo_nano   ]

# # both only work in jupyter
# df_times.style.set_properties(**{'text-align': 'left'})
# df_times.style.set_table_styles([dict(selector = 'spacetime', props=[('text-align', 'left')])])

# # # df_times.set_table_styles([dict(selector = 'spacetime', props=[('text-align', 'left')])])
# dfStyler = df_times.style.set_properties(**{'text-align': 'left'})
# dfStyler.set_table_styles([dict(selector='th', props=[('text-align', 'left')])])
# # display(df_times)

print(tabulate(df_times, headers=df_times.columns, showindex=False,  numalign="left"))


this_thisTimeBarClose            = "2022.06.16 14:15:00"
#                                "2022.06.16 14:15:00" # how I'm making it come from tradingview
this_thisTimeBarClose_pattern    = '%Y.%m.%d %H:%M:%S'
psrsed                           =                 time.strptime(this_thisTimeBarClose, this_thisTimeBarClose_pattern)
mktime                           =     time.mktime(time.strptime(this_thisTimeBarClose, this_thisTimeBarClose_pattern))
this_thisTimeBarClose_epoch      = int(time.mktime(time.strptime(this_thisTimeBarClose, this_thisTimeBarClose_pattern))+11*60*60)*1000
this_thisTimeBarClose_min15added = this_thisTimeBarClose_epoch + 15*60 * 1000

this_thisTimeBarClose_epoch_OLD      = int(time.mktime(time.strptime(this_thisTimeBarClose, this_thisTimeBarClose_pattern)))*1000
this_thisTimeBarClose_min15added_OLD = this_thisTimeBarClose_epoch + 15*60 * 1000

print(
	f'this_thisTimeBarClose           : {this_thisTimeBarClose           }\n'
	f'this_thisTimeBarClose_pattern   : {this_thisTimeBarClose_pattern   }\n'
	f'psrsed                          : {psrsed                          }\n'
	f'mktime                          : {mktime                          }\n'
	f'this_thisTimeBarClose_epoch     : {this_thisTimeBarClose_epoch     }\n'
	f'this_thisTimeBarClose_min15added: {this_thisTimeBarClose_min15added}\n'
	f'\n'
	f'backTo                           : {datetime.datetime.fromtimestamp(this_thisTimeBarClose_epoch     / 1e3)}\n'
	f'backTo                           : {datetime.datetime.fromtimestamp(this_thisTimeBarClose_min15added/ 1e3)}\n'
	f'1655403300000                    : {datetime.datetime.fromtimestamp(1655403300000/ 1e3)}\n'
	f'1655404200000                    : {datetime.datetime.fromtimestamp(1655404200000/ 1e3)}\n'
	f'this_thisTimeBarClose_epoch_OLD      = {this_thisTimeBarClose_epoch_OLD     }\n'
	f'this_thisTimeBarClose_min15added_OLD = {this_thisTimeBarClose_min15added_OLD}\n'
)