"""

------CODING EXERCISE------ *Solution at bottom

When you'd use this: each order has a few facts that belong together and shouldn't 
change after the sale. Rows from a database often come into Python as tuples too.

Each tuple is (name, seat, price).

Part 1: use one for loop to print each order, then print the total after the loop:

Ana: seat 4, $15
Leo: seat 7, $12
Kim: seat 9, $15
Total: $42

Rule: unpack each tuple into three names in the for line, so you don't need [0], [1] or [2].
------CODING EXERCISE------ 

"""
orders = [("Ana", 4, 15), ("Leo", 7, 12), ("Kim", 9, 15)]

#------CODING SOLUTION------

total = 0
for name, seat, price in orders:
    total = total + price
    print(f"{name}: seat {seat}, ${price}")
print(f"Total: ${total}")
orders[0][2] = 10