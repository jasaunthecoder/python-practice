"""

# check the prices dictionary for(for loop) the coin and it prices:
#     if that coins price is < 1:
#         cheap["coin"] = price
# print the cheap dictionary

"""

prices = {"BTC": 61000, "ADA": 0.40, "SOL": 145, "DOGE": 0.10}
cheap = {}
for coin, price in prices.items():
    if price < 1:
        cheap[coin] = price
print(cheap)

"""
# Your goal: fill cheap with every coin under $1 and its price, then print cheap once at the end.


# It's done when you see {'ADA': 0.4, 'DOGE': 0.1}.

# You already have the plan: for every coin in the dictionary, if its price is less than $1, add it to cheap. It should take about four more lines. If you're unsure how to add to a dictionary, go back to ages["Leo"] = 25.

# When it works, try one experiment: put print(coin) inside the if, change if to while, and run it. You'll see the answer to question 2 right away. Press Ctrl+C in the terminal to stop it, then change it back to if.

# Send me your code and what happened.
"""