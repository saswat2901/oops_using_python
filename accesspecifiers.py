class car():
    noofwheels=4#public
    _color="black"#protected
    __yearofmanufacture = 2017#private
class bmwa(car):
    def __init__(self):
        print(self._color)
car=car()
print (car.noofwheels)
bmwa=bmwa()
print(car.__yearofmanufacture)