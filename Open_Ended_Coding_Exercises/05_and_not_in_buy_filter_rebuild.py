"""
#-----------Python Drill Exercise Instructions-------------------------#

# Goal: go through the watchlist and buy a coin only if:
# you don't already own it
# you know its price
# its price is at or below your limit

# When you buy a coin, it moves from the watchlist to the wallet. Print both at the end.

#-----------Python Drill Exercise Instructions-------------------------#

#-----------Psuedocode code underneath-------------------#

# check each coin in the watchlist:
#     if the coin is in the wallet:
#         Dont buy it
#     else:
#         if we know its price <= buy_below price:
#             Print buy the coin at prices
#             add to wallet
#         else:
#             print "not in wallet"

#-----------Psuedocode code goes above-------------------------#
"""

wallet = ["BTC"]
watchlist = ["BTC", "ETH", "SOL", "ADA", "DOGE"]
prices = {"BTC": 60000, "ETH": 2100, "SOL": 120, "ADA": 0.40} #coins current price
buy_below = {"BTC": 65000, "ETH": 1900, "SOL": 120, "ADA": 0.50, "DOGE": 0.10} #coins buy limit price

for coin in watchlist.copy(): #coin in current iteration is in wallet
    if coin in wallet.copy():
        print(f"Dont buy {coin}")
        watchlist.remove(coin) #coin in current iteration gets removed
    else:                      #coin in current iteration is NOT in wallet
        if coin in prices:     #checks if price is known of coin in current iteration 
            if prices[coin] <= buy_below[coin]: #Indicates if coin is at or below buy limit price
                print(f"Buy {coin} at {prices[coin]}")
                wallet.append(coin) #adds the coin the crypto wallter after its bought
                watchlist.remove(coin) #removes coin from the watchlist after its bought
            else:
                print(f"{coin}'s price of {prices[coin]} not below buy price of {buy_below[coin]}")
        else:
            print(f"{coin} current price is not available to know when to buy")
print(wallet)
print(watchlist)

