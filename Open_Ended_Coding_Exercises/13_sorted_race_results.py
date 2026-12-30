"""
------CODING EXERCISE------ *Solution at bottom
The story (all one program this time): You're running a race. The list shows each runner's time in minutes, in the order they signed up.

What your program should do, in this order:

1. Make a ranked list, fastest first, without changing times. Print both lists, so you can see the 
sign-up order is still there.
2. Print the winning time using your ranked list: Winner: 24 minutes
The race is over and you don't need the sign-up order anymore. Sort times itself, then print it.
Last, add these two lines and run it:
------CODING EXERCISE------ 

"""

times = [31, 24, 45, 28]
#------CODING SOLUTION------
ranked = sorted(times)
print(times)
print(ranked)
print(f"Winner: {min(ranked)} minutes")
times.sort()
print(times)

result = times.sort()
print(result)