"""
#Problem 1 of 6: buy, sell or wait
#If the coins price <= buy_below then buy
#else if the coins price >= sell_above then sell
#else just wait as this covers anything in between
"""
coin = "ETH"
price = 2100
buy_below = 1900
sell_above = 2400

# Your goal: print one line that says whether to buy, sell or wait, and include the coin's name and its price.
if price <= buy_below:
    print(f"Buy {coin} at {price}")
elif price >= sell_above:
    print(f"Sell {coin} at {price}")
else:
    print(f"wait on buying {coin} at {price}")

"""
# It's done when:

# It still gives the right answer when you change any of the four values.
# You've run it with three different prices, so you've seen buy, sell and wait each show up once.
# You've decided what happens when the price is exactly 1900, and you can tell me why.

# Problem 2 of 6, part A: check a list of prices

# Right now you change the price by hand and run the file again each time. Make your bot do that work instead. Start a new file with this:
#check each price in the list:
    #if a price in the list is equal or below the buy_below price:
        # print buy the coin at price
    # else if the price is equal to or above the sell_above price:
        # print sell the coin at price
    # else: 
        #wait at the coins price for any price in between

"""

coin = "ETH"
prices = [1850, 1900, 2100, 2400, 2550]
buy_below = 1900
sell_above = 2400
for price in prices:
    if price <= buy_below:
        print(f"Buy {coin} at {price}")
    elif price >= sell_above:
            print(f"Sell {coin} at {price}")
    else:
         print(f"Wait on buying or selling {coin} at {price}")

"""      
# Your goal: run the file once and get one buy, sell or wait line for every price in the list.

# It's done when:

# You get five lines from one run, and each one is right.
# It still works if you add a sixth price to the list, without changing any other code.
"""