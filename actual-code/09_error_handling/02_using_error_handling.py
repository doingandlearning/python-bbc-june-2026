import logging
import traceback
from errors import BBCNumberExceedsLimitError

logging.basicConfig(
  filename="app.log",
  level=logging.DEBUG, # DEBUG, INFO, WARNING, ERROR, CRITICAL
  format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Starting program.")

while True:
  try:
    favourite_number = int(input("What is your favourite number (it must be less than 1000)? "))
    if favourite_number > 1000:
      raise BBCNumberExceedsLimitError(f"Number too large: {favourite_number}")
    print(f"One more than your favourite number is {favourite_number + 1}")
    break
  except ValueError:
    print("Sorry. That wasn't a valid input. Try again.")
    logging.error(traceback.format_exc())
  except BBCNumberExceedsLimitError:
    print("Sorry. That number is too big. It has be 1000 or less. Try again.")
    logging.error(traceback.format_exc())

logging.info("Program ended.")
