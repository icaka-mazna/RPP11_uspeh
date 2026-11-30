
import csv

with open("ocenki.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    print("Колони:", reader.fieldnames)

    for row in reader:
        print(row)
        break


