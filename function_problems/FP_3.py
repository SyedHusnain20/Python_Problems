# 3. The Flexible Math Function
# Write a function called flexible_math(operation, *args) that takes a string ("add", "subtract", "multiply") and any number of numerical arguments.
# If "add", return the sum of all *args.
# If "subtract", subtract all subsequent *args from the first argument.
# If "multiply", return the product of all *args.
import math
def maths_operations(operation, *args):
    if all(isinstance(num, (int, float)) for num in args):
        if operation == 'add':
            return sum(args)
        if operation == 'sub':
            if not args: 
                return 0
            return args[0] - sum(args[1:])
        if operation == 'mul':
            return math.prod(args)
        else:
            return "please enter a valid operation: add, sub, mul"
    else:
        return "Only enter valid numbers"

print(maths_operations("add",1,2,3,3,4))        
print(maths_operations("mul", 2, 3, 4))        
print(maths_operations("sub", 10, 2, 3))       
print(maths_operations("add", 1, "a"))         