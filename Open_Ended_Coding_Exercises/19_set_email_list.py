"""

------CODING EXERCISE------ *Solution at bottom
When you'd use this: you're sending a newsletter and some people signed up twice. 
You don't want to email them twice.

Do these in order. After step 2, keep using the same set:

Print how many signups there are.
Make a set from signups so each email appears once, then print how many there are.
Sam joins: add "sam@mail.com", then print the count.
Leo unsubscribes: remove "leo@mail.com", then print the count.
Check whether Leo is still on the list and print the answer.

------CODING EXERCISE------ 

"""
signups = ["ana@mail.com", "leo@mail.com", "ana@mail.com", "kim@mail.com", "leo@mail.com"]
#------CODING SOLUTION------
subscribed = set(signups)
print(f"Signups: {len(signups)}")
print(f"Unique emails: {len(subscribed)}")
subscribed.add("sam@mail.com")
print(f"After Sam joins: {len(subscribed)}")
subscribed.remove("leo@mail.com")
print(f"After Leo leaves: {len(subscribed)}")
print(f"Is leo on the list: {"leo@mail.com" in subscribed}")
