user_input = input("Enter your password: ")
password = "password123"
attempted_tries = 1

while user_input != password and attempted_tries < 3:
  print("Unauthorized. Please try again.")
  user_input = input("Enter your password: ")
  attempted_tries = attempted_tries + 1
  # attempted_tries += 1

if attempted_tries < 3: 
  print("Here are your secret documents.")
  