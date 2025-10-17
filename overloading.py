class square():
    def __init__(self,side):
        self.side=side

    def __add__(squone,squtwo):
        return((4*squone.side) + (4*squtwo.side))
    
squone=square(5)
squtwo=square(10)
print("sum of both the square=",squone+squtwo)