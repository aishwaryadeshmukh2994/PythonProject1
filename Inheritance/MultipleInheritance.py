class father:
    def home(self):
        print("fathers home")

class mother:
    def land(self):
        print("mothers land")

class son(father,mother):
    def mobile(self):
        print("sons mobile")

s1=son()
s1.home()
s1.land()
s1.mobile()