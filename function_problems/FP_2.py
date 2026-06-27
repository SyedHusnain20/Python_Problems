#  Temperature Converter
# Write two functions:
# celsius_to_fahrenheit(c)
# fahrenheit_to_celsius(f)
# Ensure they handle both integer and float inputs and round the result to 2 decimal places.

c = 12.78
f = 102
def cal_to_far(cal):
    if isinstance(cal, (int,float)):
        farenhiet = cal * 9/5 + 32
    return round(farenhiet,2)

def far_to_cal(far):
    if isinstance(far, (int,float)):
        celsius = (far - 32) * 5/9
    return round(celsius,2)


print(cal_to_far(c))
print(far_to_cal(f))


        
   
