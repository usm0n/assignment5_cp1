import json
from math import ceil


def parse_line(line):
    parts = line.strip("\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    colour = parts[0].strip().lower()
    text = parts[1].strip()
    if not text.isdigit():
        raise ValueError("litres must be a whole number")
    litres = int(text)
    if litres < 1 or litres > 100:
        raise ValueError("litres must be from 1 to 100")
    return (colour, litres)


def vans_needed(litres):
    return ceil(litres / 30)


def load_totals(filename):
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


assert parse_line("white,40\n") == ("white", 40)
assert parse_line(" Green , 7 ") == ("green", 7)

assert vans_needed(70) == 3
assert vans_needed(60) == 2
assert vans_needed(1) == 1

assert load_totals("no_such_file.json") == {}


totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv") as file:
        file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_litres = 0
    errors = []

    number = 1
    for line in lines:
        number += 1
        if line.strip() == "":
            continue
        try:
            colour, litres = parse_line(line)
            totals[colour] = totals.get(colour, 0) + litres
            today_litres += litres
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")

    with open("errors.txt", "w") as file:
        for error in errors:
            file.write(error + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_litres} litres\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Litres today: {today_litres}")
    print(f"Vans needed: {vans_needed(today_litres)}")

    if len(totals) == 0:
        print("Totals: none")
    else:
        print("Totals:")
        for colour, litres in totals.items():
            print(f"{colour}: {litres}")

        top_colour = ""
        top_litres = 0
        for colour, litres in totals.items():
            if litres > top_litres:
                top_colour = colour
                top_litres = litres
        print(f"Top colour: {top_colour} ({top_litres} litres)")
