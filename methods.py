class employee:
    def empdetails(self):#instance method
        self.name="bryn"
    @staticmethod #decorator
    def message():#static method
        print("hellow moto")

employee=employee()
employee.empdetails()
print(employee.name)
employee.message()#it can be called with or without object



class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

result = MathUtils.add(10, 5)
print(result)  # ✅ 15
