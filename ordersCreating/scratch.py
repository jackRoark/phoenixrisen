import datetime
spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M_%S_%f_utc')
spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
print(spacetime)

from datetime import datetime
space = datetime.utcnow().isoformat(sep=' ', timespec='milliseconds')
print(space)