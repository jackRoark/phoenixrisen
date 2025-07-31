
import datetime
from datetime import timezone
input_string = '250519_0000'
date_time_obj = datetime.datetime.strptime(input_string, "%y%m%d_%H%M")
print(date_time_obj)
bar = datetime.datetime.strptime(input_string,'"%y%m%d_%H%M"')
print(bar)
foo = int(datetime.datetime.strptime(input_string,'"%y%m%d_%H%M"').replace(tzinfo=timezone.utc).timestamp() * 1e3)
print(foo)