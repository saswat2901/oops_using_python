class musicinstru():
    noofkey=12
class stringinstru(musicinstru):#this calss had inherited from the up level
    woodtype="sesam"
class guitar(stringinstru):#this class will inherit its up level along with there up level just by inheriting its up level
    def __init__(self):
        self.noofstr=6
        print ("guitar is {} string musical instrument made up of {} wood with no of keys {}".format(self.noofstr,self.woodtype,self.noofkey))

guitar=guitar()