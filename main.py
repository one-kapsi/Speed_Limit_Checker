distance_km = 10 #km

speed_limit = 100 #km/h

min_time_seconds = (distance_km / speed_limit)*3600
print(min_time_seconds)

import datetime

entry_time = datetime.datetime.now().replace(microsecond=0)
exit_time = entry_time + datetime.timedelta(seconds=365) # oszukuje i dodaje 5 min zeby zobaczyc czy dziala

travel_time = exit_time - entry_time

travel_time_seconds = travel_time.total_seconds()

if travel_time_seconds < min_time_seconds:
    print("ticket!")
else:
    print("No ticket!")



