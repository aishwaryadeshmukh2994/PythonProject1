# for i in range (11,22,1):
#     print(i**3)

# for i in range(5,51,5):
#     print(i)
#
# j = int(input("Enter a number"))
# for i in range(1,11):
#     print(i*j)
# While loop
# num = 50
# while num <61:
#     print(num)
#     num+=1

# 2

# num = 2
# while num < 21:
#     print(num)
#     num = num + 2
#Table of 2
# i= 1
# num = int(input("Enter a number:")) #2
# while i < 11 :
#     print(num*i)
#     i = i + 1

# num =  int(input("Enter a number :"))
# if num >= 50:
#     print("Student is pass")
# else:
#     print("Student is not pass")
#

# char = input("Enter a char :")
# if char == "a":
#     print("Char match")
# else:
#     print("Char not match")

# num = int(input("Enter a number: "))
# if num >= 75 and num <=100:
#     print("Grade A")
# elif num >= 65 and num <75:
#     print("Grade B")
# elif num >= 50 and num <65:
#     print("Grade C")
# elif num >= 35 and num <50 :
#     print("Grade D")
# elif num >100:
#     print("Invalid number ")
# else :
#     print("fail")

# marks = int(input("Enter your pre marks :"))
# if marks >= 500:
#     print("selected for mains")
#     print("Preparing for mains")
#     mainmarks = int(input("Enter your mains marks:"))
#     if mainmarks >= 300:
#         print("selected for interview")
#         print("preparing for interview")
#         interviewmarks = int(input("Enter your interview marks :"))
#         if interviewmarks >= 200:
#             print("selected in interview")
#         else:
#             print("rejected")
#     else:
#         print("not selected for interview")
#
# else:
#     print("not selected for mains")

def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            # This is the default or 'catch-all' case
            return "Something's wrong with the Internet"

# Practice calls:
print(http_error(int(input("enter number"))))
print(http_error(500))






