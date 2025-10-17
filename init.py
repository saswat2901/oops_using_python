# class employee:
#     def enterempdetails(self):
#         self.name="tom"
#     def displayempdetails(self):
#         print(self.name)
# employee=employee()
# employee.displayempdetails()#here it will throw an erroras the method where the attribudte is defined is not included, to get rit of this error we will be using __init__ method
class employee:
    def __init__(self,name):#here name is a prameter
        self.name=name  #self.name is an instice attribute
    def displayempdetails(self):
        print(self.name)
employee1=employee("mathew")
employee2=employee("joshep")
employee1.displayempdetails()
employee2.displayempdetails()