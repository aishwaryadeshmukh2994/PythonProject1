# def f1():
#     num1 = int(input("Enter first number"))
#     num2 = int(input("Enter second number"))
#
#     Add = num1 + num2
#     print("Addition of num1 & num2", Add)
#
# f1()

#Find square of number

# def f2(num1):
#     Square = num1 * num1
#     print("Square of num1", Square)
#
# f2(int(input("Enter a number")))

# Multiple parameter

# def stdInfo(Name, roll_no,percentage):
#     print("Student name", Name)
#     print("Student roll no", roll_no)
#     print ("Student percentage", percentage)


# stdInfo("Monu",1,67)
# stdInfo("Monu",1,67)
# stdInfo("sonu",2, 75)


def getStudentName():
   name="Amol"
  # print("hello")
   return name

s1=getStudentName()     #amol
print(s1)
print(getStudentName())


def greet():
    return "Hello"
s2=greet()
print(s2)


def Calculator(num1,num2):

    Add = num1+num2
    Sub = num1-num2
    mult = num1*num2
    div = num1/num2

    return Add,Sub,mult,div

Cal = Calculator(int(input("Enter 1num")),4)
print(Cal)