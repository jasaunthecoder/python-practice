"""
#-----------------------------------------------------------------------------------------#
# Problem 2, part B: several coins

# This one is a step up. Start a new file with this:

#check each coins price in the price dictionary:
    #then check the coins price in the buy_below dictionary:
        #if the coin price is <= the buy_below price:
            #print buy coin at price
        #else: 
            #check the coins price in the sell_above dictionary:
                #if coins price is >= the coins sell_above price:
                    #print sell this coin at price
                #else:
                    #wait on buying or selling this coin at price
#-----------------------------------------------------------------------------------------#
"""

prices = {"BTC": 61000, "ETH": 1900, "SOL": 145, "ADA": 0.95}
buy_below = {"BTC": 60000, "ETH": 1900, "SOL": 150, "ADA": 0.40}
sell_above = {"BTC": 75000, "ETH": 2400, "SOL": 210, "ADA": 0.90}
for coin, price in prices.items(): #c in coin_c and price_c indicates the current price
    if price <= buy_below[coin]:
        print(f"Buy {coin} at {price}")
    elif price >= sell_above[coin]:
        print(f"Sell {coin} at {price}")
    else:
        print(f"wait on buying or selling {coin} at {price}")

"""
# Your goal: print one buy, sell or wait line for each coin, using that coin's own price and its own limits.

# It's done when:

# You get four lines from one run, and each one is right.
# You can add a fifth coin to the three dictionaries without changing any other code.
# No coin names or prices are typed into your logic.
"""