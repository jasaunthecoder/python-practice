"""

------CODING EXERCISE------ *Solution at bottom
When you'd use this: a function lets you write the math once and reuse it with any number.

The story: in the 52-week savings challenge, you save $1 in week 1, $2 in week 2, 
$3 in week 3, and so on. How much do you have at the end?

Write a function called total_saved that takes the number of weeks and returns the total. 
Then these lines go at the bottom:
------CODING EXERCISE------ 
print(total_saved(4))
print(total_saved(10))
print(total_saved(52))
"""

#------CODING SOLUTION------

def total_saved(weeks):
    total = 0
    for week in range(1, weeks + 1):
        total += week
    return total
print(total_saved(52))