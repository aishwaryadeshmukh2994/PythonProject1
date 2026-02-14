class demo:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def add (self):
        add = self.num1+self.num2
        print("Addition of numbers is :", add)

    def sub(self):
        sub = self.num1-self.num2
        print("Substraction of numbers is :", sub)

    def mul(self):
        mult = self.num1*self.num2
        print("multiplication of numbers is :", mult)

    def div(self):
        div= self.num1/self.num2
        print("Division of numbers is :", div)

obj = demo(10,25)
obj.add()
obj.div()
obj.sub()
obj.mul()

obj2 =demo(5,10)
obj2.add()
obj2.sub()





