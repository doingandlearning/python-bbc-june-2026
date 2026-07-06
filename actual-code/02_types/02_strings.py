first_name = "Kevin"
last_name = "Cunningham"
my_favourite_number = 42
# concatenate -> "join together"
full_name = first_name + " " + last_name
print(full_name)
print("Hello " + first_name + ", how are you today?") # annoying to have to remember spaces!
print(first_name + " has a favourite number. It is " + str(my_favourite_number) + ".")

# f-string -> formatted string!
print(f'{first_name} has a favourite number. It is {my_favourite_number}.')

print("This is also a string. Isn't it nice!\nThis will be on a new line.")

print(f"""{first_name} said, "Isn't this nice".
This is another line.
This is a line after that.""")

print(first_name.count("z"))
print(first_name.upper())
print(len(first_name))
print(first_name.center(50))
print(first_name.ljust(50))
print(first_name.rjust(50))

print(first_name.isdigit())
print(first_name.isalpha())

