trade = ("BTC", 60000, 0.02)

"""
# This is one finished trade: coin, price, amount. It already happened, so it should never change.

# 1. Print the coin and the price using their indexes.
# 2. Print what the trade cost: price times amount.
# 3. Unpack it with coin, price, amount = trade, then print coin.
# 4. As your last line, try to change the price: trade[1] = 65000.
"""

print(trade[0], trade[1])
print(f"price is ${trade[1] * trade[2]}")
coin, price, amount = trade
print(coin)
print(amount)
# trade[1] = 65000 # To illustrate that tuples are immutable