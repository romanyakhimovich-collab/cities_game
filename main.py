import random

cities = [
    "Moscow", "Saint-petersburg", "Novosibirsk", "Kazan", "Nalchik", "Krasnodar", "Ryazan", "Vladivostok",
    "Kiev", "Volgograd", "Dushanbe", "Erevan", "Astana", "Ashgabat", "Tashkent", "Bishkek", "Minsk",
    "Baku", "Chisinau", "Tbilisi", "Riga", "Vilnius", "Tallinn", "Warsaw", "Prague", "Budapest",
    "Sofia", "Belgrade", "Zagreb", "Sarajevo", "Skopje", "Tirana", "Ljubljana", "Bratislava", "Bucharest",
    "Hanoi", "Oslo", "Omaha", "Atlanta", "Amsterdam", "Dubai", "Istanbul", "London", "New York", "Kyoto"
]
used_cities = []
lives = 3
print("Hello! This is city game! Here you will be able to study your geography")
comp_choice = random.choice(cities).lower()
used_cities.append(comp_choice)
print("Computer chose a city: {}. ".format(comp_choice))
while lives > 0:
  print("Now it's your turn to name a city: ")
  gamer_choice = input().lower()
  gamer_choice_cap = gamer_choice.capitalize()
  comp_choice_cap = comp_choice.capitalize()
  if gamer_choice not in [c.lower() for c in cities]:
    print("This city '{}' is not in our list. Try another one.".format(gamer_choice_cap))
    lives -= 1
  elif gamer_choice in used_cities:
    print("This city '{}' has already been named. Try another one.".format(gamer_choice_cap))
    lives -= 1
  elif gamer_choice[0] != comp_choice[-1]:
    print("Oops, your city '{}' does not start with '{}'. ".format(gamer_choice_cap, comp_choice[-1].upper()))
    lives -= 1
  else:
    print("Good job! You named '{}'. ".format(gamer_choice_cap))
    used_cities.append(gamer_choice)
    available_cities_for_comp = [
        city.lower() for city in cities
        if city.lower() not in used_cities
        and city.lower().startswith(gamer_choice[-1])
    ]
    if not available_cities_for_comp:
      print("Congratulations! You won! The computer ran out of cities to name. ")
      break
    comp_choice = random.choice(available_cities_for_comp)
    used_cities.append(comp_choice)
    print("Computer chose a city: {}. ".format(comp_choice))
  if lives == 0:
    print("You lose! You ran out of lives. The last city was '{}'. ".format(comp_choice))
    break
  print("Lives remaining: {}. ".format(lives))
print("Game Over!")

