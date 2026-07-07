empty_tuple = tuple()  # or ()
print(empty_tuple)
print(type(empty_tuple))

#         -5       -4          -3        -2         -1
#          0        1           2         3         4
names = ("Fran", "Hamdalah", "Becky", "Halimah", "Elvin")
print(len(names))
print(names)

print(names[0])  # accessing by index -> look up by position!
print(names[3])
print(names[1:4]) # slicing data -> start:end
print(names[2:])  # start:  -> assumes up to the end!
print(names[:3])  #   :end  -> from the start up to but not including the end
print(names[4])
print(names[-1])

print("Elvin" in names)  # check for membership!

for name in names:
  print(f"{name} works at the BBC.")

print(names.count("Fran"))
print(names.count("Kevin"))

target = "Elvin"

if target in names:
  print(f"{target} found at index {names.index(target)}")
else:
  print(f"{target} not found in data.")


more_names = ("Olivia", "Kirsty", "Daniel", "Ben")

all_the_names = (names, more_names, ("Kwannie", "Kevin"))
print(all_the_names[1][2])

channels = ("bbc1", "bbc2", "cbeebies")
first_channel = channels[0]
second_channel = channels[1]
third_channel = channels[2]

# unpack the tuple
_, second_channel, _ = channels

# Benefits:
# - Memory efficient
# - Faster
# - Signal intent
# - Safe to pass around