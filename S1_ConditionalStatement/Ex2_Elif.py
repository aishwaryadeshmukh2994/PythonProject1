marks = int(input("Enter the marks :"))

if marks >= 90:
    print("Students grade A+")

elif marks >=75 and marks <90:
    print("Students grade A")
elif marks >=50 and marks <75:
    print("Students grade B")
elif marks >=35 and marks <50:
    print("Students grade C")
elif marks >=0 and marks <35 :
    print("Student fails")
else:
    print("Please enter a valid marks")

