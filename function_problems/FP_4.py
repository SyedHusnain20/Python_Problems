# def add_item(item, my_list=[]):
#     my_list.append(item)
#     return my_list

# print(add_item(1))
# print(add_item(2))
# print(add_item(3, []))
# print(add_item(4))



# def create_multipliers():
#     return [lambda x: i * x for i in range(4)]

# multipliers = create_multipliers()
# print([m(10) for m in multipliers])



# x = 10
# def foo():
#     x = x + 5
#     print(x)
# foo()



# x = [1, 2, 3]
# y = x
# y.append(4)
# print(id(x))
# print(id(y))
# print(x is y)



# def add(a, b=[]):
#     b.append(a)
#     return b

# print(add(1))
# print(add(2))
# print(add(3))


# x = 256
# y = 256
# print(x is y)



# x = 258
# y = 258
# print(id(x))
# print(id(y))
# print(x is y)



# a = [1, 2, 3]
# b = a[:]
# b.append(4)
# print(a)
# print(b)



# funcs = []
# for i in range(3):
#     funcs.append(lambda: i)

# print(funcs[0]())
# print(funcs[1]())
# print(funcs[2]())



# print(type(1) == type(1.0))
# print(isinstance(True, int))
# print(True + True + False)



# def func(x, y=None):
#     if y is None:
#         y = []
#     y.append(x)
#     return y

# print(func(1))
# print(func(2))
# print(func(3))


# x = "hello"
# y = "hello"
# print(x is y)

# x = "hello world"
# y = "hello world"
# print(x is y)