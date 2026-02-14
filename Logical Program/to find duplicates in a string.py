input = "I am a good python coder"
text = input.replace(" ","")
char_count={}
duplicates=[]

for char in text:
    if char in char_count:
        char_count[char]= char_count[char]+1
    else:
        char_count[char]=1

for char in text:
    if char_count[char]>1:
        duplicates.append(char)



print(duplicates)
print( char_count)

# # 1. Define the string we want to check
# text = "hello world"
#
# # 2. Create an empty dictionary to store counts
# char_counts = {}
#
# # 3. Create an empty list to store the duplicates we find
# duplicates = []
#
# # 4. Loop through every character in the string
# for char in text:
#     # If the character is already in our dictionary, increase its count
#     if char in char_counts:
#         char_counts[char] += 1
#     # If it's not there yet, add it and set the count to 1
#     else:
#         char_counts[char] = 1
#
# # 5. Check our dictionary and find which letters have a count greater than 1
# for char in char_counts:
#     if char_counts[char] > 1:
#         duplicates.append(char)
#
# # 6. Print the result
# print("The duplicate characters are:", duplicates)