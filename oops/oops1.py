class Car:
    # brand=None,
    # model=None

    def __init__(self,userbrand,usermodel):
        self.brand=userbrand
        self.model=usermodel

car1=Car("Honda","City")
print(car1.brand)
print(car1.model)

class Fraction:

    def __init__(self,n,d):
        self.__num=n
        self.den=d

    def __str__(self):
        return "{}/{}".format(self.__num,self.den)
    
    def __add__(self,other):
        temp_num=self.__num*other.den+other.__num*self.den

        temp_den=self.den*other.den

        return "{}/{}".format(temp_num,temp_den)


frac1=Fraction(4,5);
frac2=Fraction(3,8);

print(frac1)   
print(frac1+frac2)        