import json
import csv

with open("movies.csv") as file:
  reader = csv.DictReader(file)
  data = []
  for row in reader:
    data.append(row)

with open("movies.json", "w") as file:
  file.write(json.dumps(data, indent=2))
