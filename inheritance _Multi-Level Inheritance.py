class Grandfather:
    def land(self):
        print("10 acres og land")
class Father(Grandfather):
    def house(self):
        print("3BHK")
class Child(Father):
    def gold(self):
        print("100g Gold")
c=Child()
c.land()
c.gold()
c.house()

# Self chaining
class a:
    def __init__(self):
        self.a=10
class b(a):
    def __init__(self):
        self.b=20
        a.__init__(self)
class c(b):
    def __init__(self):
        self.c=30
        # a.__init__(self)
        b.__init__(self)
ob=c()
print(ob.c)
print(ob.b)
print(ob.a)