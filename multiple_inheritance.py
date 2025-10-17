class operatingsystem():
    multitasking=True
    name="mac os"

class apple():
    website="www.apple.com"
    name="apple"

class macbook(operatingsystem,apple):#if some attribute are going to be same then it will priortize the fist class attribute
    def __init__(self):
        if self.multitasking is True:
            print("this is a multitasking system. visit {}".format(self.website))
            print("and the name is {}".format(self.name))
#here this class is inheriting from multyiple classes i.e operatingsystem and apple
macbook=macbook()