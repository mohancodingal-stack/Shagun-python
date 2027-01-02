name = input("Enter your name: ")
mood = input("How are you feeling today? happy/sad/tired: ")
energy = int(input("Enter your energy level from 1 to 10: "))
if mood == "happy":
    if energy < 4:
        print(f"Take it easy {name}.") 
    elif energy > 7:
        print(f"You're full of energy today {name}!")
    else:
        print(f"You're doing okay {name}. Keep going!")

if mood == "sad":
    if energy < 4:
        print(f"I'm sorry to hear that you're feeling sad {name}.")
    else:
        print(f"Hang in there {name}!") == advice
elif mood == "tired":
    if energy < 4:
        print(f"Rest is important {name}. Make sure to take care of yourself.")
    else:
        print(f"Use that energy to power through the day {name}!") 
