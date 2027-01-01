"""
------CODING EXERCISE------ *Solution at bottom
Your goal: write 3 separate for loops. Each one uses range() and prints one seat number per line.

Part A: every seat, 1 to 12.
Part B: only the odd seats: 1, 3, 5, 7, 9, 11.
Part C: count down from 12 to 1, then print Show time! once.

Rules

Use one for loop with range() for each part.
Don't type 1 or 12 as the seat numbers in your loops. Get them from my_theater.
Test it: change last_seat to 20. All three parts should still be right without changing anything else.


------CODING EXERCISE------ 

"""
first_seat = 1
last_seat = 12

#------CODING SOLUTION------
# for num in range(first_seat, last_seat+1):
#     print(num)

for num in range(first_seat, last_seat + 1, 2):
    print(num)

# for num in range(last_seat, first_seat - 1, -1):
#     print(num)

# print("Show Time")