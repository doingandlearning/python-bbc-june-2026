age = 13
is_teenager = None

if age > 12 and age < 20:
  is_teenager = True
else:
  is_teenager = False

print(is_teenager)

is_teenager = True if age > 12 and age < 20 else False 



# ternary   age > 12 && age < 20 ? True : False