class apple:#base class
    manufacturer="apple inc."
    website="www.apple.com"
    def contactdetails(self):
        print("to contact us log in to",self.website)
class macbook(apple):#derive class
    def __init__ (self):
        self.yofmanufacture=2024

    def manufacturedet(self):
        print ("this a laptop manufactred on{} by{}".format(self.yofmanufacture,self.manufacturer))#here we can use the attribute of the parent class or the base class

macbook=macbook()
macbook.manufacturedet()
macbook.contactdetails()
