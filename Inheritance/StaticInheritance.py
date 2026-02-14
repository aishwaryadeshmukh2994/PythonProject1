class test:

   @staticmethod
   def m1():
        print("static method m1")

class test2(test):

    @staticmethod
    def m2():
        print("static method m2")

test2.m1()
test2.m2()

