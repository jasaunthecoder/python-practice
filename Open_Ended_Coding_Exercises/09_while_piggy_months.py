"""
------CODING EXERCISE------ *Solution at bottom

The story: Your piggy bank starts with $5. Every month you put in $10. 
You keep going while it has less than $50.

What your program should do:

Each month, print the month number and how much is in the piggy bank.
After the last month, print how many months it took and the final amount.

Your first line should look like this:

Month 1: $15

------CODING EXERCISE------
"""

#------CODING SOLUTION------

add_savings_amt = 10
piggy_savings = 5
month = 0

while piggy_savings < 50:
    piggy_savings += add_savings_amt
    month += 1
    print(f"Month {month}:  ${piggy_savings}")
    

print(f"It took {month} months to save ${piggy_savings}")