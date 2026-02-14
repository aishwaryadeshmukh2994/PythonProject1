#factorial number
from tabnanny import check

# num = int(input("Enter the number"))
#
# factorial = 1
# for i in range(1, num +1):
#     factorial = factorial * i
#
# print("factor of", num,"is",factorial )


# 2 :Swap two numbers without using a temporary variable:
# a = 1
# b = 2
#
# print("value of a:", a)
# print("value of b:", b)
#
# a, b =b,a
# print("value of a:", a)
# print("value of b:", b)

# 3:  Check if a string is a palindrome:

# str = "12321"
# rev_str = str[::-1]
#
# if str == rev_str:
#     print("string is palindrome")
# else:
#     print("string is not palindrome")

# 7. Find the sum of all elements in a list

# list = [1,2,3]
# total_elements = len(list)
# sum = 0
# for i in range(0,total_elements+1):
#     sum = sum+i
#
# print(sum)


#8.Count the occurrences of a character in a string

# string = input("enter a string")
# char = input("Enter a character to count")
#
# count = 0
# for ch in string:
#     if ch == char:
#         count += 1
#
# print("the characher", ch,"appears", count,"times")

# string = "programmgram"
# checked = ""
# for ch in string :
#     if ch not in checked:
#         count= string.count(ch)
#         print(ch,"=",count)
#         checked += ch


#Find the largest number in string

# nums = [1,2,3,4,5]
# largest = nums[0]
#
# for i in nums:
#     if i>largest:
#         largest = i
# print("largest number = ", largest)


#Remove duplicates from lists
#
# dup = [2,3,2,4,1,3,4,5,6]
# unique = list(set(dup))
# print(unique)

#Check the prime num

# num = int(input("Enter a number : "))
#
# if num <=1:
#     print("number is not prime")
# elif num==2:
#     print("2 is prime number")
# elif num>2:
#     for i in range (2, num):
#         if (num%i)==0:
#             print(num,"this is not prime number")
#             break
#     else:
#         print(num,"this is  prime number")



