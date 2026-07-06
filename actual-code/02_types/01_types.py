my_favourite_number = 42
print(my_favourite_number)
print(type(my_favourite_number)) # int -> integer -> whole number

my_favourite_number = 4.2
print(my_favourite_number)
print(type(my_favourite_number)) # float -> decimal
# my_favourite_number  # dunder method (double underscore)

print(my_favourite_number + 1)
print(my_favourite_number - 1)

my_favourite_number = my_favourite_number + 1

print(my_favourite_number * 2)
print(my_favourite_number / 2)
print(round(my_favourite_number ** 2, 2))

# reassign my variable to "forty-two"
my_favourite_number = "forty-two"
print(my_favourite_number)
print(type(my_favourite_number))  # str -> string -> text/numbers/emojis

my_favourite_number = True
print(my_favourite_number)
print(type(my_favourite_number)) # bool -> boolean -> True/False

my_favourite_number = None
print(my_favourite_number)
print(type(my_favourite_number)) # NoneType -> null, undefined