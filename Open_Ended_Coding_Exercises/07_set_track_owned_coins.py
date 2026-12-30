# buys is only your past buys

buys = ["BTC", "SOL", "BTC", "ETH", "SOL", "BTC"]

""" Instructions for Drill
# 1. Start: turn buys into a set called owned. Print it.
# 2. You buy a new coin, ADA. Put "ADA" into owned.
# 3. You sell all your ETH. Take "ETH" out of owned.
# 4. You buy more BTC. Put "BTC" into owned again, then print how many coins are in it.
# 5. Check two coins: print whether "SOL" is in owned, then whether "DOGE" is. 
# One should be True and the other False.
# 6. Experiment: make your last line print(owned[0]) and see what happens.
"""

owned = set(buys)

owned.add("ADA")
owned.remove("ETH")
print(len(owned))
owned.add("BTC") # was meant to illustrate that an element in a set() can only occur once
print(len(owned))
print("SOL" in owned)
print("DOGE" in owned)
print(owned[0]) # this was meant to break to illustrate that a set() is unordered and has no index