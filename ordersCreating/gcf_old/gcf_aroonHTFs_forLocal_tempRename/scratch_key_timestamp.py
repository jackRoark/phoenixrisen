import datetime
signalID = 'HIGH_230830-1100_eins'
signalID = 'FXS_231218-2220_zwei_revs_long_10_2'
signalID = 'YGG_230901-0925_eins_trio_short_rrr_3_5'
spacetime_utc = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc') + signalID.split('_')[0]
spacetime_est = datetime.datetime.now().strftime('%y%m%d_%H%M_%S_%f_now_') + signalID.split('_')[0]
print("utcnow:::", spacetime_utc)
print("now::::::", spacetime_est)