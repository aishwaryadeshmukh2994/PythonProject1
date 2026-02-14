class demo:

    def __init__(self,num):
        print("constructor is running")

        self.num=num

    def square(self):
        print("square of", self.num, "is", self.num*self.num)

    def cube(self):
        print("cube of",self.num,"is", self.num*self.num*self.num)



d1 = demo(2)
d1.square()
d1.cube()



