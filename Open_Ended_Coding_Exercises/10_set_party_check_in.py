"""
------CODING EXERCISE------ *Solution at bottom

The story: You're working the door at a party. 
People scan their ticket, but some go out and 
scan again when they come back.

What your program should do:

Go through the scans in order.
If it's someone's first scan, print Welcome, Maya! and remember them.
If they've already scanned, print Welcome back, Maya!
At the end, print how many different people came, and how many scans were repeats.

------CODING EXERCISE------ 

"""
rsvp = ["Maya", "Leo", "Maya", "Sam", "Leo", "Ana", "Maya"] # each element in rsvp list counts as guest in *for loop* //line 24

#------CODING SOLUTION------

check_ins = set()
scan_track = {}

for guest in rsvp:
    if guest not in check_ins:
        check_ins.add(guest)
        scan_track[guest] = scan_track.get(guest, 0)
        print(f"Welcome {guest}!")
    else:
        scan_track[guest] += 1
        print(f"Welcome back, {guest}!")


print(f"{len(check_ins)} people attended the party, and there were {sum(scan_track.values())} total repeat scans")

