class practice1():

     def m1(self):
         print("Running first non-static method m1")

     def m2(self):
        print("Running second non-static method m2")

     def squareofNumber(self, num):
        print("Square of ", num, "is", num*num)

     def Addition(self,num1,num2):
        print("Addition of" ,num1,"&" ,num2 ,"is", num1+num2 )

s1 = practice1()
s1.m1()
s1.m2()
s1.squareofNumber(5)
s1.Addition(3,4)


s2 = practice1()
s2.squareofNumber(8)
s2.Addition(5,-3)



