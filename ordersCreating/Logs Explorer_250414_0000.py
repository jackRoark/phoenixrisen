from datetime import datetime, timedelta

# Function to convert your string into the desired format
def format_timestamps(input_string):
    # Parse the input string into a datetime object
    date_time_obj = datetime.strptime(input_string, "%y%m%d_%H%M")
    
    # Create the start and end timestamps with a 9-minute delta
    start_timestamp = date_time_obj
    end_timestamp = date_time_obj + timedelta(minutes=9)
    
    # Format the output in the desired ISO 8601 format
    formatted_start = start_timestamp.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    formatted_end   =   end_timestamp.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    tradesClosedS   = start_timestamp.strftime("%Y-%m-%d %H:%M:%S")  
    tradesClosedE   =   end_timestamp.strftime("%Y-%m-%d %H:%M:%S")  
    
    # Create the final output strings
    result = (
        f'timestamp >= "{formatted_start}"\n'
        f'timestamp <= "{formatted_end}"\n'
        f"'start': fn_epochIso('{tradesClosedS}'),\n"
        f"'end'  : fn_epochIso('{tradesClosedE}'),"
    )
    
    return result

# Test the function
test_string = "260116_1837" # ||||||||||||||||||||||||||||||||||||||||||||||||||||
output = format_timestamps(test_string)
print(output)
# timestamp >= "2025-04-27T13:36:00.000Z"
# timestamp <= "2025-04-28T13:27:00.000Z" 

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
print()
print('now_okada::', fn_epochIso('now_okada'))


# raw_coordinates = input.string(defval='
# | 2025-05-08 12:40:21 | 2025-05-08 13:20:25 | Short  |    0.5474      |    0.5606      |', title='Raw Coordinates')
# timestamp >= "2025-05-27T17:00:00.000Z"