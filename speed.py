import datetime
import json
import sys
import os

plate_numbers = []
filename = "plates.json"

if  os.path.exists(filename):
    with open(filename,"r") as file:
        database = json.load(file)
else:
    database = {}

distance_km = 10 #km

speed_limit = 100 #km/h

min_time_seconds = (distance_km / speed_limit)*3600

entry_time = sys.argv[1]
exit_time = sys.argv[2]
plate_numbers = sys.argv[3:]

time_format = "%H:%M:%S"
entry_time = datetime.datetime.strptime(entry_time, time_format)
exit_time = datetime.datetime.strptime(exit_time, time_format)
travel_time = exit_time - entry_time

travel_time_seconds = travel_time.total_seconds()

v = int((distance_km / travel_time_seconds)*3600)

print(entry_time)
print(exit_time)
print(f"minimum seconds is {min_time_seconds}")

print(f"travel time is {travel_time_seconds}")
print(plate_numbers[0])
if v > speed_limit: # if time ti travel is shorter it means that speed is higher therefore there must be a ticket issued
    print(f"ticket! Average speed was {v}")
    plate_number = plate_numbers[0]
    if plate_number in database:
            database[plate_number] = database[plate_number] + 1
            print(f" number of tickets for {plate_number} is {database[plate_number]}")
    else:
            database[plate_number] = 1
            print(f" first ticket for{plate_number}")
    with open(filename, "w") as file:
        json.dump(database, file, indent=4)
        print(f"{plate_number[0]} added to the ticket data base")
else:
    print("No ticket!") #if the travel time is higher it means that the speed was lower, so no ticket



