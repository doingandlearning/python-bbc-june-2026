authenticated = True
role = "producer"           # journalist, producer, engineer
programme = "newsnight"     # newsnight, panorama, breakfast
assigned_programme = "newsnight"
programme_status = "live"
restricted = True
clearance_level = 4
time_of_day = "night"       # day or night

if authenticated:
    if role == "journalist" or role == "producer" or role == "engineer":
        if programme == assigned_programme:
            if programme_status == "live":
                if restricted:
                    if clearance_level >= 5:
                        if time_of_day == "night":
                            if role == "engineer":
                                print("Access granted for restricted overnight broadcast.")
                            else:
                                print("Only engineers may access restricted programmes overnight.")
                        else:
                            print("Access granted.")
                    else:
                        print("Insufficient clearance level.")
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
        else:
            print("You are not assigned to this programme.")
    else:
        print("Invalid role.")
else:
    print("User not authenticated.")