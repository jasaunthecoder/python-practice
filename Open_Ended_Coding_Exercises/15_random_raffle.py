import random

# Definition: random is a built-in module for making random picks.

# colors = ["red", "blue", "green"]
# print(random.choice(colors))   # one random item, list unchanged
# random.shuffle(colors)         # mixes up the list itself

"""

------CODING EXERCISE------ *Solution at bottom

The story (one program): you're running a raffle.

Pick one random winner and print Winner: Leo
Mix up the list, then print it.
Take the last name off the mixed list and print Second prize: Sam. That name should be gone from the list.
Print how many names are left.

------CODING EXERCISE------ 

"""

names = ["Maya", "Leo", "Sam", "Ana", "Zoe"]

#------CODING SOLUTION------
print(f"We are starting out with {len(names)} raffle names: {", ".join(names)}.")
first_winner = random.choice(names)
names.remove(first_winner)
print(f"The first place winner is {first_winner}, and the {len(names)} names left are {", ".join(names)}.")
random.shuffle(names)
second_winner = names.pop()
print(f"The second place winner is {second_winner}, and thank you to our {len(names)} participants {", ".join(names)}.")
print(f"Congratulations to our winners {first_winner} and {second_winner}!")
