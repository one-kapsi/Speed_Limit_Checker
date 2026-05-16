import json
import random

filename = "plates.json"
database = {}

prefixes = ["WA", "KR",]

print("generating random plate numbers")

while len(database) < 10:
    start = random.choice(prefixes)
    end = str(random.randint(10000,99999))
    random_plates = start+end
    ticket_numbers = random.randint(1,5)

    database[random_plates] = ticket_numbers

with open(filename, "w") as file:
    json.dump(database, file, indent=4)

print("wygenerowano ticketow")