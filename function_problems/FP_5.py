# 5. Closure: The Exponent Maker
# Write a function called make_exponentiator(power) that returns a new function. The returned function should take a single number and raise it to the power specified in the outer function.

# import math
# def make_exponentiator(power):
#     def multiplier(x):
#         return pow(x,power)
#     return multiplier

# square = make_exponentiator(2)
# cube = make_exponentiator(3)

# print(square(7))
# print(cube(7))