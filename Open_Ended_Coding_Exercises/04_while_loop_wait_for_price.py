""" Exercise Drill instructions at the bottom
#-----------Psuedocode code goes underneath-------------------#
# if you check the price of coin:
#     print current price
#     the coin price is now =  to price -35
#     print coin price dropped x amount of times
#     if the price <= buy_below:
#         print(buy coin at price)
#-----------Psuedocode code goes Above-------------------#
"""
coin = "ETH"
price = 2100
buy_below = 1900
drop = 50

x = 0
while price > buy_below:
    print(price)
    price -= drop
    x += 1
    print(f"{coin} dropped in price by ${drop} {x} times")
    print(f'Buy {coin} at ${price}')

"""
# Pretend ETH falls by drop(variable) dollars every time your bot checks.

# Your goal: keep checking until the price reaches your buy limit, then buy.

# It's done when:

# It prints the price at every check, then one buy line at the end.
# It also prints how many times the price dropped.
# It stops by itself, with no Ctrl+C.
# It still works if you change drop to 50.
"""