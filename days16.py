from datetime import datetime
import re

def main():
    # 1) Current date/time and components
    now = datetime.now()
    day = now.day
    month = now.month
    year = now.year
    hour = now.hour
    minute = now.minute
    timestamp = now.timestamp()  # seconds since 1970-01-01 (float)

    print("Now:", now)
    print("Day:", day)
    print("Month:", month)
    print("Year:", year)
    print("Hour:", hour)
    print("Minute:", minute)
    print("Timestamp (seconds since epoch):", timestamp)

    # 2) Format the current date using "%m/%d/%Y, %H:%M:%S"
    formatted = now.strftime("%m/%d/%Y, %H:%M:%S")
    print('Formatted now ("%m/%d/%Y, %H:%M:%S"):', formatted)

    # 3) Parse the string "Today is 5 December, 2019." -> convert to datetime/time
    s = "Today is 5 December, 2019."
    # Extract the date substring (day Month, Year)
    m = re.search(r'(\d{1,2}\s+[A-Za-z]+,\s*\d{4})', s)
    if m:
        date_str = m.group(1)                 # "5 December, 2019"
        parsed_dt = datetime.strptime(date_str, "%d %B, %Y")
        parsed_date = parsed_dt.date()
        parsed_time = parsed_dt.time()        # will be 00:00:00 because time not provided
        print("Parsed datetime from string:", parsed_dt)
        print("Parsed date:", parsed_date)
        print("Parsed time (default):", parsed_time)
    else:
        print("No date found in string:", s)

    # 4) Time difference between now and next new year (next Jan 1 at 00:00:00)
    # Choose next Jan 1 (if today is already Jan 1 midnight, this will be one year ahead)
    next_new_year = datetime(now.year + 1, 1, 1)
    delta_to_new_year = next_new_year - now
    days_ny = delta_to_new_year.days
    secs_ny = delta_to_new_year.seconds
    hours_ny = secs_ny // 3600
    minutes_ny = (secs_ny % 3600) // 60
    seconds_ny = secs_ny % 60
    print("Time until next New Year ({}): {} days, {:02}h:{:02}m:{:02}s".format(
        next_new_year.date(), days_ny, hours_ny, minutes_ny, seconds_ny))

    # 5) Time difference between 1970-01-01 and now
    epoch = datetime(1970, 1, 1)
    delta_since_epoch = now - epoch
    print("Time since 1970-01-01:", delta_since_epoch)
    print("Total seconds since epoch (int):", int(delta_since_epoch.total_seconds()))
    print("Total days since epoch (float):", delta_since_epoch.total_seconds() / 86400)

if __name__ == "__main__":
    main()
