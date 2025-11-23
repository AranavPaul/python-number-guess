# How many players are playing?
# Print number and player's name from each player.
# Computer will choose random number
# Person who is closest to computer number show his name as winner

import random
import utility

#Game introduction
utility.draw_logo()
print("---Welcome to the guess game---")
player = int(input("How many players are playing: "))
utility.clear_screen()

#Game's functionality
winner = ''
difference = 100
computer_choice = random.randint(1, 100)
print("---Closest to computer's number wins---")
i = 1

while i <= player:
    print(f"---Player: {i}---")
    name = input("Player's name:")
    number = int(input(f"{name} choose your number(1-100):"))

    diff = abs(computer_choice - number) #abs() returns absolute value of number
    if diff < difference:
        winner = name
        difference = diff
    utility.clear_screen()
    i = i+1

print(f"Computer chooses:{computer_choice}")
print(f"The winner is {winner}")