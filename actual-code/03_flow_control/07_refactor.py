authenticated = True
role = "producer"           # journalist, producer, engineer
programme = "newsnight"     # newsnight, panorama, breakfast
assigned_programme = "newsnight"
programme_status = "live"
restricted = True
clearance_level = 4
time_of_day = "night"       # day or night

# code smell -> too many nest ifs!
import sys

if not authenticated:
  print("User not authenticated.")
  sys.exit(0)


if not role == "journalist" or not role == "producer" or not role == "engineer":
  print("Invalid role.")
  sys.exit(0)


if programme != assigned_programme:
  print("You are not assigned to this programme.")
  sys.exit(0)

if programme_status == "live":
    if restricted and clearance_level >= 5 and time_of_day == "night":
      if role == "engineer":
          print("Access granted for restricted overnight broadcast.")
      else:
          print("Only engineers may access restricted programmes overnight. You are not authorized.")
    else:
        if time_of_day == "night":
            if role == "engineer":
                print("Access granted for overnight broadcast.")
            else:
                print("Overnight access restricted to engineers.")
        else:
            print("Access granted.")
else:
    print("Programme is not live.")

    
