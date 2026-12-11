import csv

# 1. Save a mini French dataset
with open("french_vocab.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["french", "english"])
    writer.writerow(["avenir", "future"])
    writer.writerow(["aisance", "ease"])

# 2. Read each row back by column name
with open("french_vocab.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["french"], "->", row["english"])