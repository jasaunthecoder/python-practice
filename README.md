
# Python Practice

These are open ended exercises that i have claude create for me in combination with doing the Data Camp Associate python track. I find the data camp track to be a little too easy and I feel like it doesnt force you think logically from scratch. Its good for teaching you syntax and programming theory. However a good computer programmer thinks logically about how to solve a problem step by step from scratch and that involves creating psuedocode(as ive learned in the harvard CS50X course) before writing the actual code.

I believe when learning to code you should be focused on doing difficult problems that force you to think so you can build the nuero plasticity that allows your brain to create the nueral network needed to be a great software engineer.

## How I work

- Plan in pseudocode first
- If its not too obvious i guess the terminal ouput first and then run the code and see if it matches my output predictions

## Drill Log

| File                              | What it does                                                                                                                              | What broke                                                                                                                                                 | What I learned                                                                                                                                                                                                                                                                                                                |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 01_if_else_buy_sell_check.py      | It teaches you how to use conditional statements for the bot to assess if it should buy, sell or wait on buying the specified crypto coin | I typed the prices into the conditions instead of using my variables, so one result was wrong.                                                             | I learned how to use conditionals to make the bot know when to buy, sell or hold at a specified price.                                                                                                                                                                                                                        |
| 02_dict_lookup_coin_limits.py     | This drill teaches you to automate the previous conditionals using a for loop.                                                            | I used three nested for loops, so each coin was checked against every coin's limits. Bitcoin printed "Sell" because it was compared with Ethereum's limit. | Use a loop to visit every coin, but look up a value by its key when I already know which one I want, like buy_below[coin]. <br /><br />When making automated scripts in python, mastering for loops is one of the foundational python concepts you will use time and time again to automate the buy, sell, and wait process. |
| 03_for_loop_filter_cheap_coins.py | This teaches you to look for the price of a coin under a certain condition                                                                | my first plan to use a while loop would have stopped at the first coin under a dollar and miss the rest                                                    | Writing the pseudocode out showed me I needed a for loop, because I had to check every coin. Then i simply nested an if statement.                                                                                                                                                                                            |

## Next

These drills also help build toward the neccessary foundations to handcode or just even understand the underlying code structure of making an automated trading bot, whether you want to hand code one yourself or use AI or wonder how a thirdparty bot your using is working "under the hood". For me i plan on using it to build the skills so i can manually handcode my own crypto bot. This will also help me learn how to really use python without relying on AI.

I find it even more neccessary to build the muscle memory to understand what your coding now that people are overly relying on AI to code. You need evaluate that code that AI writed and the only way to do that is to build the foundation of writing the code yourself.
