class a():
    def method(self):
        print("this method belongs to a")
    pass
class b(a):
    def method(self):
        print("this method belongs to b")
    
    pass
class c(a):
    def method(self):
        print("this method belongs to c")
    pass
class d(b,c):
    pass
d=d()
d.method()
#this error is called daimond problem as the result depend on the class which is forword,this is a disadvantage of multiple inhertance