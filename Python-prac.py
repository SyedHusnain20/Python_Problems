#Given a list of numbers, return the sum of only the even ones.
# nums = [1,3,4,34,87,7,8,9,8,7,8,7,98,7]
# sum = 0
# for num in nums:
#     if num % 2 == 0:
#         sum+=num
# print(sum)

#Given a string, return it reversed — without using any built-in reverse function

# str = "My name is hasnain"
# reversed = ""
# for i in range(1,(len(str))+1):
#     reversed+=str[(-i)]
# print(reversed)

#Given a list, return True if it has any duplicates, False if not

# my_list = [1,2,3,3,4,9,7,8]
# def duplicates(lst):
#     duplicates = False
#     for num in lst:
#         count = lst.count(num)
#         if count >=2:
#             duplicates = True
#             break
#     return duplicates

#Given a list of numbers, return all pairs that add up to a target number. (e.g. [1,2,3,4], target 5 → [(1,4),(2,3)])

# my_list = [1,2,3,4,12,7,8,9,8,7,6]
# target = 12
# def target_sum(lst,target):
#     targetsum = []
#     for i in my_list:
#         for j in my_list:
#             if i+j == target:
#                 targetsum.append((i,j))
#     return targetsum
# print(target_sum(my_list,target))

#Given a list of numbers, find the longest streak of consecutive numbers. (e.g. [4,2,1,6,3,5] → streak is 1,2,3,4,5,6 → length 6)

# my_list = [42, 12, 5, 49, 23, 1, 38, 15, 50, 27, 9, 33, 44, 2, 19, 28, 7, 11, 45, 30, 14, 22, 3, 36, 48, 8, 25, 17, 31, 40]
# def streak_cal(lst):
#     current_streak = 1
#     max_streak = 1
#     sort = sorted(lst)
#     for i in range(len(lst)):
#         if sort[i] == (sort[i-1]+1):
#             current_streak+=1
#         else:
#             if current_streak>max_streak:
#                 max_streak = current_streak
#             current_streak = 1
#     if current_streak>max_streak:
#                 max_streak = current_streak
                
#     return max_streak
# print(streak_cal(my_list))

#Given a string, return a dictionary that shows how many times each character appears

# my_str = "Hello world"
# def char_counter(str):
#     my_dict = {}
#     for char in str:
#         if char != " ":
#             if char not in my_dict:
#                 my_dict[char] = 1
#             else:
#                 my_dict[char] +=1
#     return my_dict 

# print(char_counter(my_str))

#The Goal: You are given a list containing n distinct numbers. The numbers should ideally be a perfect sequence from 0 to n, but exactly one number is missing. Find the missing number.
# sequence = [0,1,2,3,4,5,7]
# def seq(lst):
#     for i in range(0,len(lst)):
#         if (lst[i+1] - lst[i]) != 1:
#             missing = lst[i]+1
#             break
#     return missing
# print(seq(sequence))

