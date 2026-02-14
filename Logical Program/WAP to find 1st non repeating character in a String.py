input = input("Enter a string ")

clear_inpt = input.replace(" ", "")

count_char = {}

for char in clear_inpt:
    if char in count_char:
        count_char[char] = count_char[char]+1

    else:
        count_char[char] = 1
        break

for char, count in count_char.items():
    if count_char[char] == 1:
        print("first not repeating chr = ", char)



# # 1. Use a different name for the variable so you don't overwrite 'input'
# user_input = input("Enter a string: ")
#
# # 2. Clean the string
# clear_inpt = user_input.replace(" ", "")
#
# count_char = {}
#
# # 3. Count characters
# for char in clear_inpt:
#     if char in count_char:
#         count_char[char] += 1
#     else:
#         count_char[char] = 1
#
# # 4. Find the first non-repeating character
# # We loop through the original string to maintain the order
# for char in clear_inpt:
#     if count_char[char] == 1:
#         print("First non-repeating character is:", char)
#         break # This stops the loop as soon as we find the first one
# else:
#     # This runs if the loop finishes without finding a count of 1
#     print("No non-repeating characters found.")



