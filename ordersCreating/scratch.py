from time import sleep
import datetime
spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
print("waiting 3 sec......it's now: ", spacetime)
sleep(3)
spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
print("finished sleeping. it's now: ", spacetime)
