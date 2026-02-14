# Input: "Python and Data Science"
# Output: "Science Data and Python"

# inp = "Python and Data Science"
#
# inp = inp.split()
#
# rev = inp[::-1]
#
# output = " ".join(rev)
# print(output)

 #identifer, #variables)x= 10

#6. Length without len()
# count = 0
# for i in "hello":
#     count += 1
# print(count)
#
lst = [1,3,4,56,76,32,45,67,54]
lst.sort()
rev = []
for i in range(len(lst)-1, -1,-1):
    rev.append(lst[i])
print(rev)



# # list.reverse()
# #
# # # print list()
# rev = [10,45,67,89,6]
# reverse = []
#
# for i in range(len(rev)-1,-1,-1):
#     reverse.append(rev[i])
#
# print(reverse)