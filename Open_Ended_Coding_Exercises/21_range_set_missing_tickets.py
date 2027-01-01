"""
------CODING EXERCISE------ *Solution at bottom
When you'd use this: finding gaps, like tickets nobody used, invoice numbers that got skipped, 
or days missing from your price data.

The story: you sold tickets numbered 1 to 10. At the door, each ticket gets scanned, 
and a few were scanned twice by accident. Which tickets never showed up?
------CODING EXERCISE------ 
Rules

Use a set to handle the double scans.
Use range() to go through every ticket number.
Use total_tickets instead of typing 10.

"""
total_tickets = 10
scanned = [3, 1, 7, 3, 10, 5, 1, 8]
#------CODING SOLUTION------
unique_scans = set(scanned)
missing_tickets = []
for ticket in range(1, total_tickets + 1):
    if ticket not in unique_scans:
        print(f"Ticket {ticket} is missing")
        missing_tickets.append(ticket)
print(f"Missing {len(missing_tickets)} tickets")