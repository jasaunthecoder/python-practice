"""
------CODING EXERCISE------ *Solution at bottom

The story is you have a Lemonade stand selling a cup for $3

Ask how many cups they want, and print the cost of that order.
Ask Another order? (yes/no). If yes, go back to step 1.
If no, print the total cups and total money for the day.

------CODING EXERCISE------ 

"""

#------CODING SOLUTION------
cost = 3
another_order = ""
total = 0

while another_order != "No":
    sell_order = input("How many cups of lemonade do you want? \n")
    total += int(sell_order) * cost
    print (f"That will be ${total} for {sell_order} cups of lemonade")
    another_order = input("Do you want another order? \ntype: Yes/No \n")


print(f"Your order will be ${total} for {sell_order} cups of lemonade")