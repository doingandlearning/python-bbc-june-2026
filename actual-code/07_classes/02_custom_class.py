user1 = {
  "name": "Becky",
  "role": "Data analyst",
  "team": "HR",
  "interests": ["Data viz", "Joining big data sets"]
}

user2 = {
  "nam": "Ben",
  "roe": "AI Apprentice",
  "tem": "BBC Spark",
  "interests": "Visual Basic"
}

class WebUser:
  def __init__(self, name, role, team, interests):
    self.name      = name
    self.role      = role
    self.team      = team
    self.interests = interests

  def __str__(self):
    return f"WebUser called {self.name} working in {self.team}"

  def introduce(self):
    print(f"Hi! I'm {self.name} and I am a {self.role}.")

  def greet(self, other):
    print(f"Hi {other.name}! It's nice to meet you. I'm {self.name}.")

user3 = WebUser("Olivia", "Data analyst", "Spark", ["SQL", "Python", "Tableau"])
print(user3)
user3.introduce()

user4 = WebUser("Kwannie", "SWE", "Spark Team", interests=["continuous improvement"]) 
print(user4)
user4.introduce()
user4.greet(user3)


class Car:
    def __init__(self, make, model, fuel_level):
        self.make = make
        self.model = model
        self.fuel_level = fuel_level  # percentage, 0-100

    def __str__(self):
        return f"{self.make} {self.model} ({self.fuel_level}% fuel)"

    def drive(self, distance_km):
        fuel_used = distance_km * 0.5  # made-up fuel usage rate
        if fuel_used > self.fuel_level:
            print(f"Not enough fuel to drive {distance_km}km!")
        else:
            self.fuel_level -= fuel_used
            print(f"Drove {distance_km}km. Fuel remaining: {self.fuel_level}%")

    def refuel(self, amount):
        self.fuel_level = min(100, self.fuel_level + amount)
        print(f"Refuelled. Fuel level now: {self.fuel_level}%")


car1 = Car("Toyota", "Corolla", 80)
car2 = Car("Tesla", "Model 3", 100)

print(car1)
car1.drive(50)
car1.refuel(20)

print(car2)
car2.drive(150)

class Article:
    def __init__(self, headline, author, section, word_count):
        self.headline = headline
        self.author = author
        self.section = section
        self.word_count = word_count
        self.views = 0
        self.published = False

    def __str__(self):
        status = "Published" if self.published else "Draft"
        return f"[{status}] {self.headline} by {self.author} ({self.section})"

    def publish(self):
        self.published = True
        print(f"'{self.headline}' is now live.")

    def record_view(self):
        if not self.published:
            print("Can't view an unpublished article!")
        else:
            self.views += 1

    def is_long_read(self):
        return self.word_count > 1000


article1 = Article("Storms to batter coast this weekend", "Becky", "Weather", 450)
article2 = Article("Inside the new AI apprenticeship scheme", "Ben", "Technology", 1400)

print(article1)
article1.record_view()          # blocked, not published yet
article1.publish()
article1.record_view()
article1.record_view()

print(f"{article1.headline} has {article1.views} views")
print(f"{article2.headline} is a long read: {article2.is_long_read()}")


class ThreeDPrint:
  def __init__(self, model_name, material, print_time_hours):
    self.model_name = model_name
    self.material = material
    self.print_time_hours = print_time_hours
    self.is_printed = False

  def __str__(self):
    status = "Printed" if self.is_printed else "Not printed"
    return f"{self.model_name} ({self.material}) - {status}"

  def start_print(self):
    if self.is_printed:
      print(f"{self.model_name} has already been printed.")
    else:
      print(f"Starting print of {self.model_name} using {self.material}. Estimated time: {self.print_time_hours} hours.")
      self.is_printed = True