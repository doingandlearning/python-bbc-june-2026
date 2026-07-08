file = open("testing.txt")
# <_io.TextIOWrapper name='testing.txt' mode='r' encoding='UTF-8'>
print(file.tell())

# .read()
contents = file.read()  # Returns the whole of the file as a string
print(contents)
print(type(contents))
print(file.tell())
file.seek(0)

# .readlines()  !!!
contents = file.readlines()
print(contents)
print(type(contents))

for item in contents:
  print(item.strip())

file.seek(0)

# .readline()
line = file.readline()

while line:
  print(line.strip())
  line = file.readline()

file.seek(0)

# !!!
for line in file:
  print(line.strip().upper())