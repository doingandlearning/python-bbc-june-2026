def print_message_with_borders(message, border_symbol="=", border_length=20):
  """
  Print a message with a border around it.
  Why? Where? What to remember? How to use it? What are the parameters?

  message: str - the message to print
  border_symbol: str - the symbol to use for the border (default is "=")
  border_length: int - the length of the border (default is 20)
  """
  print(border_symbol * border_length)
  print(message)
  print(border_symbol * border_length)

# print_message_with_borders("Hello from Birmingham", "*", 21)
# print_message_with_borders(border_symbol=".", message="Hello from Preston", border_length=18)
# print_message_with_borders(message="Hello from London", border_length=17)
# print(print_message_with_borders("Hello from Belfast", "🤖", 9))

def get_message_with_borders(message, border_symbol="=", border_length=20):
  """
  Get a message with a border around it.
  Why? Where? What to remember? How to use it? What are the parameters?

  message: str - the message to print
  border_symbol: str - the symbol to use for the border (default is "=")
  border_length: int - the length of the border (default is 20)
  """
  formatted_message = f"""{border_symbol * border_length}
{message}
{border_symbol * border_length}"""
  return formatted_message

print(get_message_with_borders("Hello from Glasgow!"))

with open("hello.txt", "w") as file:
  file.write(get_message_with_borders("Hello from Glasgow!"))
