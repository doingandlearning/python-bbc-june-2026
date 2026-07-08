import logging
import traceback

logging.basicConfig(
  filename="app.log",
  level=logging.DEBUG, # DEBUG, INFO, WARNING, ERROR, CRITICAL
  format="%(asctime)s - %(levelname)s - %(message)s"
)
