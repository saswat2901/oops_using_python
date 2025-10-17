class employee:#class
    def empdetails(self):#method
        self.name="mathew" #instance attribute,here self is object
        print("the name is ",self.name)#using self the output will be "the name is mathew"
        age=24
        print("the age is",age) # here we have not used self but still we are getting result,but if we use the age attribute in any other method then we willl be unable to use it 

    def empdetailstr(self):#method
        print("the name is ",self.name)#using self the output will be "the name is mathew"
        print("the age is",age)#now for this it will throw this error "  File "f:\py23\self.py", line 15, in <module>employee1.empdetailstr()  File "f:\py23\self.py", line 11, in empdetailstr print("the age is",age)NameError: name 'age' is not defined"*/

employee1=employee()#object
employee1.empdetails() 
employee1.empdetailstr() 