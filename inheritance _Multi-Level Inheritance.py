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