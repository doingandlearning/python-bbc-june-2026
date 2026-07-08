import csv

with open("movies.csv") as file:
  reader = csv.reader(file)
  next(reader)
  for row in reader: 
    if int(row[1]) > 2020:
      print(row[0])

with open("movies.csv") as file:
  reader = csv.DictReader(file)
  for row in reader: 
    print(row)
    if int(row["Year"]) > 2020:
      print(row["Title"])

# with open("movies.csv", mode="a", newline="") as file:
#   writer = csv.writer(file)
#   writer.writerow(["Enemy Mine", "1985", "Wolfgang Peterson", "Sci-fi"])
with open("movies.csv", mode="a", newline="") as file:
  writer = csv.DictWriter(file, fieldnames=["Title", "Year", "Director", "Genre"])
  writer.writerow({
    "Title": "Back to the Future" ,
    "Year": "1985",
    "Director": "Robert Zemeckis",
    "Genre": "Sci-fi"
  })