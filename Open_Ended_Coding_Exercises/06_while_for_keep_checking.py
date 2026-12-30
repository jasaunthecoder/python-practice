watchlist = ["ETH", "SOL"]
prices = {"ETH": 13, "SOL": 11}

# put these 7 lines in order and indent them
while watchlist:
    for coin in watchlist.copy():
        if prices[coin] <= 10:
            print(f"Buy {coin} at {prices[coin]}")
            watchlist.remove(coin)
        else:
            prices[coin] -= 1

""" Instructions for Drill
The goal: buy each coin once it falls to 10 or less. If it isn't there yet, its price drops by 1 before the next round.

while watchlist: means "keep going while there's anything on the list." An empty list counts as false, so the loop ends by itself once you've bought everything.

Before you run it, guess:

Which coin gets bought first?
How many rounds does the while make in total?
"""