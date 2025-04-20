from datetime import datetime, timedelta

def get_formatted_datetime(hours):
    # Get current UTC time
    utc_now = datetime.utcnow()

    # Subtract 6 hours
    six_hours_ago = utc_now - timedelta(hours=hours)

    # Format the datetime
    formatted_datetime = six_hours_ago.strftime('%y%m%d_%H%M')[:-2]

    return formatted_datetime

print(get_formatted_datetime(1))