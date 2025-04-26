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
    formatted_end = end_timestamp.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    
    # Create the final output strings
    result = f'timestamp >= "{formatted_start}"\ntimestamp  <= "{formatted_end}"'
    
    return result

# Test the function
test_string = "250425_1540"
output = format_timestamps(test_string)
print(output)
