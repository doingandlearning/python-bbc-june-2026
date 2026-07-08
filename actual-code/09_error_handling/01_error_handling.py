# 1. Logic errors - developer has made a mistake
#    -> want our program to crash! 
#    -> log a complete message for us and a nice message for our users
# 2. Runtime errors - connection is closed, database full, data center power center
#    -> log a complete message for us and a nice message for our users
#    -> retry after a couple of seconds
#    -> back-up strategy


# Python will create the error ->  we have handle it
# We will create the error -> and we have handle it
import logging
import traceback

logging.basicConfig(
  filename="app.log",
  level=logging.DEBUG, # DEBUG, INFO, WARNING, ERROR, CRITICAL
  format="%(asctime)s - %(levelname)s - %(message)s"
)

try: # anything that's risky -> user, file system, database, network
  open("doesnotexist")
  int("this is a number")
except ValueError:
  print("I need digits, not letters!")
except FileNotFoundError as e:
  # send to the user
  print(f"Sorry! I can't find that file!")
  # send to the engineers
  logging.error(traceback.format_exc())

print("Hello!! 👋")