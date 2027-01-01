"""
------CODING EXERCISE------ *Solution at bottom

Step 1. Create the function. Name it find_missing. It takes two parameters:

total_tickets: how many tickets were sold, like 10
scanned: the list of tickets scanned at the door

Step 2. Find the missing tickets inside it. Use the same steps as drill 4:

Turn scanned into a set.
Start an empty list for the missing tickets.
Loop through every ticket number, and add the ones that weren't scanned to your list.

Don't print anything inside the function.

Step 3. Return two things, separated by a comma: the list of missing tickets, and how many are in it. 
It looks like this:

return first_thing, second_thing

------CODING EXERCISE------ 

"""

#------CODING SOLUTION------

def find_missing(total_tickets, scanned):
    missing = []
    unique_scans = set(scanned)
    for ticket in range(1, total_tickets + 1):
        if ticket not in unique_scans:
            missing.append(ticket)
    return missing, len(missing)


missing, count = find_missing(10, [3, 1, 7, 3, 10, 5, 1, 8])
print(f"Event 1: {missing}, {count} missing")

missing, count = find_missing(6, [1, 2, 2, 5, 6])
print(f"Event 2: {missing}, {count} missing")