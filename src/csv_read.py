import csv
with open("orders.csv", "r") as f:
    reader = csv.reader(f)

    print(reader)

    for row in reader:
        print(row)
    