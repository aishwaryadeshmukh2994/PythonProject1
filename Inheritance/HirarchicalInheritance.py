class father():
    def home(self):
        print("fathers home")

    def Land(self):
        print("fathers Land")

class son1(father):
    def mobile(self):
        print("Son1's mobile")

class son2(father):
    def car(self):
        print("Son2's car")


print("Son1's property")
s1=son1()
s1.home()
s1.mobile()

print("-----------------------------")
print("Son2's property")
s2=son2()
s2.Land()
s2.car()
