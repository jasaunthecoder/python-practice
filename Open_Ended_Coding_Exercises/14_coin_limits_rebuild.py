"""
------CODING EXERCISE------ *Solution at bottom

The story: you check your coins once a day. Each coin has its own buy limit and its own sell limit.

What your program should do, for every coin:

If the price is at or below its buy limit, print something like SOL at $120: buy
If the price is at or above its sell limit, print the same kind of line with sell
Otherwise, print it with wait

You should end up with 4 lines, one per coin.

------CODING EXERCISE------ 

"""

prices = {"BTC": 105000, "ETH": 2100, "SOL": 120, "ADA": 0.60}
buy_below = {"BTC": 85000, "ETH": 1900, "SOL": 130, "ADA": 0.50}
sell_above = {"BTC": 100000, "ETH": 2400, "SOL": 200, "ADA": 0.80}

#------CODING SOLUTION------

"""
check each coin, price in prices:
    if the coins price <= buy_below price:
        print coin at ${price}: buy
    elif the coins >= sell_above price:
        print coin at ${price}: sell
    else:
        print wait
"""

for coin, price in prices.items():
    if price <= buy_below[coin]:
        print(f"{coin} at ${price}: buy")
    elif price >= sell_above[coin]:
        print(f"{coin} at ${price}: sell")
    else:
        print(f"{coin}: wait")