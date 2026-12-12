import csv
import regex as re

def get_mons():
    avail_mons = {}
    with open("monitors.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        head = next(reader)  # Read the header row
        name = head.index("Monitor Name")  # Get the index of the "Monitor Name" column
        resolution = head.index("Name")  # Get the index of the "Name" column
        for row in reader:
            avail_mons[row[name]] = row[resolution]

    return avail_mons

def get_id(mon_name):
    avail_mons = {}
    with open("monitors.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        head = next(reader)  # Read the header row
        name = head.index("Monitor Name")  # Get the index of the "Monitor Name" column
        resolution = head.index("Name")  # Get the index of the "Name" column
        for row in reader:
            avail_mons[row[name]] = row[resolution]
        result = re.search(r"[0-9]\Z", avail_mons[mon_name])
        if result:
            return result
        else:
            return ""

if __name__ == "__main__":
    _avail_ = get_mons()
    for mon in _avail_:
        print(mon)