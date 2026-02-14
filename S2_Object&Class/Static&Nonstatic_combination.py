class Demo2:

    def m1(self):
        print("running non static method m1")

    def Additon(self, num1,num2):
        print("Addition of", num1, "&",num2, "=", num1+num2)

    @staticmethod
    def m2():
        print("runninng static method m2 ")

    @staticmethod
    def multiplication(num1,num2):
        print("multiplication of", num1, "&",num2, "=", num1*num2)


Demo2.m2()
Demo2.multiplication(10,20)

s1=Demo2()
s1.m1()
s1.Additon(10,20)
s1.multiplication(10,20)