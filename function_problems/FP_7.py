# 8. Recursive List Flattener
# Write a recursive function flatten_list(nested_list) that takes a list of arbitrary depth 
# (lists inside lists inside lists) and returns a single, flat, 1D list.
# Example: flatten_list([1, [2, [3, 4], 5], 6]) should return [1, 2, 3, 4, 5, 6].

my_list = [1, [2, [3, 4], 5], 6]
def flatten_list(my_list):
    result = []
    for val in my_list:
        if isinstance(val, list):
            result.extend(flatten_list(val))
        else:
            result.append(val)
    return result

print(flatten_list(my_list))