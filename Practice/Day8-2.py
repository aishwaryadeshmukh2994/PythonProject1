# Reverse string without using function

# input = "Aishwarya"
# rev = ""
#
# for char in input:
#     rev = char+rev
#
# print(rev)

#wap " Data science" wala

# input = "Data Science"
# input = input.split()
# rev = input [::-1]
#
# output = " ". join(rev)
# print(output)

# input = "Data science"
# word = ""
# rev = ""
# for char in input:
#     if char == " ":
#         rev = " "+word+rev # " " + Data + ""
#         word = ""
#     else:
#         word = word + char # " "+ Data+ ""
#
# rev = word + rev
# print(rev)

# input_str = "Data science"
# word = ""
# rev = ""
#
# for char in input_str:
#     if char == " ":
#         # Prepend the current word and a space to the front
#         rev = " " + word + rev
#         word = ""
#     else:
#         # Build the current word character by character
#         word += char
#
# # Add the final word (which doesn't have a trailing space) to the front
# rev = word + rev
#
# print(rev)

#**********************************************************************************************

# input = "Python and Data Science "
# #Output = " nohtyP dna ataD ecneicS"
# rev = ""
# word = ""
#
# for char in input:
#     if char == " ":
#         rev = rev + " " + word # nohtyp dna atad
#         word = ""
#
#     else:
#         word = char + word #atad
#
# rev = rev + word
# print(rev)

#********************************************************************************************************

# input = "32.054,23"
#new = ""
#■ Expected Output: "32,054.23"
#
# for char in input:
#     if char == ".":
#         new = new + char.replace(".",",")
#     elif char == ",":
#         new = new + char.replace(",",".")
#     else:
#         new = new + char
# print(new)
#
# for char in input:
#     if char == ".":
#         new = new + ","
#     elif char == ",":
#         new = new + "."
#     else:
#         new = new+char
# print(new)


#*******************************************************************************************************************

# s = input("Enter a string: ")
#
# freq = {}
#
# for ch in s:
#     if ch in freq:  # r in freq
#         freq[ch]+=1
#
#     else:
#         freq[ch]=1  #{p :1, r:2, o:1,
#
# print(freq)


#**********************************************************************************************************************
#Find the frequency in the string
# s = input("Enter a string: ")
#
# freq = {}
#
# for ch in s:
#     freq[ch] = freq.get(ch, 0) + 1
#
# for ch, count in freq.items():
#     if count > 1:
#         print(ch, count)


# 9. Duplicate characters
# s = "programming"
# print({c for c in s if s.count(c) > 1})


#***********************************************************************************

#Larget / smallesh word in sentence

# sentence = input("Enter a sentence: ")
#
# words = sentence.split()
# print(words)  # ['i', 'am', 'a', 'good', 'python', 'coder']
# largest_word = words[0]
#
# for word in words:
#     if len(word) > len(largest_word):
#         largest_word = word
#
# print("Largest word:", largest_word)
# print("Length:", len(largest_word))


#**************************************************************************************
#First non - repeating charcher

# s = input("Enter a string: ")
# s = s.lower()
# freq = {}
#
# # Step 1: count frequency
# for char in s:
#     if char in freq:
#         freq[char] += 1
#     else:
#         freq[char] = 1
#
#
# # Step 2: find first non-repeating character
# for char in s:
#     if freq[char] == 1:
#         print("First non-repeating character:", char)
#         break
# else:
#     print("No non-repeating character found")


#***********************************************************************************************
# WAP to remove duplicates

# s = input("Enter a string: ") # swiss
# result = ""
#
# for ch in s:
#     if ch not in result:
#         result += ch  #swi
#
# print("After removing duplicates: ", result)

#****************************************************************8

#Find duplicates in list

# str = input("Enter a string: ")
# freq = {}
#
# # Step 1: count frequency
# for char in str:
#     if char in freq:
#         freq[char] += 1
#     else:
#         freq[char] = 1
#
# for char in freq:
#     if freq[char] > 1:
#        print(char,freq[char])