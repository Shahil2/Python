# single level
class Father:
    def house(self):
        print("Father owns a house")

class Son(Father):
    def bike(self):
        print("Son owns a bike")

obj = Son()
obj.house()
obj.bike()

# multi level inheritance
class Grandfather:
    def house(self):
        print("Grandfather owns a house")

class Father(Grandfather):
    def car(self):
        print("Father owns a car")

class Son(Father):
    def bike(self):
        print("Son owns a bike")

obj = Son()
obj.house()
obj.car()
obj.bike()