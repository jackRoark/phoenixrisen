
import datetime
from datetime import timezone

print(int(datetime.datetime.now(timezone.utc).timestamp()))
print(    datetime.datetime.now(timezone.utc).timestamp() )