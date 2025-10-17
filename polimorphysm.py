#overriding
class employee():
    def setworkinghours(self):
        self.noofworkinghrs=40

    def displayworkinghrs(self):
        print(self.noofworkinghrs)

class trainee(employee):
    def setworkinghours(self):
        self.noofworkinghrs=45

    def restnoofworkighrs(self):
        super().setworkinghours()#to get the working hours of the base class

employee=employee()
employee.setworkinghours()
print("number of working hours are", end=' ')
employee.displayworkinghrs()
trainee=trainee()
trainee.setworkinghours()
print("number of working hours are", end=' ')
trainee.displayworkinghrs()
trainee.restnoofworkighrs()
print("number of working hours are", end=' ')
trainee.displayworkinghrs()