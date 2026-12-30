"""
------CODING EXERCISE------ *Solution at bottom

The story: You run a café. Each order is locked in as (item, price, quantity).

What your program should do:

Go through the orders and unpack each one into three names.
Print each line like this: Latte: 2 x $5 = $10
Print the grand total.
Then try to change the latte's price to 6. Read the error, and put a # in front of that line.

------CODING EXERCISE------ 

"""

#------CODING SOLUTION------

orders = [("Latte", 5, 2), ("Bagel", 3, 4), ("Tea", 4, 1)]
grand_total = 0

for order in orders:
    item, price, quantity = order
    print(f"{item}: {quantity} x ${price} = ${quantity * price}")
    grand_total += quantity * price

#orders[0][1] = 6
print(f"${grand_total}")