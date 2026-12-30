"""
------CODING EXERCISE------ *Solution at bottom

Definition: range(start, stop, step) gives you numbers in order. 
It includes the start but leaves out the stop.

What your program should do:

EX 1: Count down from 10 to 1, one number per line, then print Liftoff!
EX 2: Print the fuel checks: every even number from 2 to 20, including 20.
EX 3: Add up every number from 1 to 100 with a loop, and print the total.

------CODING EXERCISE------ 

"""

#------CODING SOLUTION------
#ex: 1
for i in range(10, 0, -1):
    print(i)
print("Liftoff!")

#ex: 2
check = []
for i in range(2, 21, 2):
    check.append(i)
    print(i)
print(f"{len(check)} fuel checks")

#ex: 3
total = 0
for i in range(101):
    total += i
print(total)