""" PsuedoCode -  Drill instructions at bottom of script 
# check if each coin in watchlist:
#     if coin is in wallet: 
#         print skip: 
#     elif coin is not in wallet: 
#         check the coin current price in prices: -
#             check the coin buy_below price in buy_below:
#                 if the prices[coin] < buy_below[coin]:
#                     print buy
"""    
    
watchlist = ["BTC", "ETH", "SOL", "ADA", "DOGE"]
wallet = ["BTC"]
prices = {"BTC": 58000, "ETH": 1850, "SOL": 160, "ADA": 0.35}
buy_below = {"BTC": 60000, "ETH": 1900, "SOL": 150, "ADA": 0.40, "DOGE": 0.12}
            
for coin in watchlist.copy(): #check every coin in watch list
    if coin in wallet: 
        print(f"skip: {coin} is in wallet")
        watchlist.remove(coin)
    elif coin not in wallet: # the check for coins not in the wallet
        if coin in prices: #coin in the price
            if prices[coin] <= buy_below[coin]: 
                print(f"Buy {coin} at {prices[coin]}")
                wallet.append(coin)
                watchlist.remove(coin)
            else:
                print(f"skip buying {coin}")
        else:
            print(f"Dont buy because we dont know {coin}'s current price")
print(watchlist)    


# Your goal: print "Buy" or "Skip" for every coin on the watchlist. Only buy a coin if its price is at or below its limit and you don't already own it.

# It's done when:

# You get five lines, and each one is right.
# loose psuedo code prediction:
# 1.skip
# 2.buy eth at 1850
# It doesn't crash. Look closely at DOGE before you start.
# No coin names are typed into your logic.