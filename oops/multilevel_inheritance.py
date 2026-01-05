class Grandparent():
    def properties(self):
        print("50 cent land and 1 huge house")

class Parent(Grandparent):
    def vehicle(self):
        print("bmw i7")

class Child(Parent):
    def gadgets(self):
        print("iphone,ipad")

child_instance1=Child()

child_instance1.gadgets()
child_instance1.vehicle()
child_instance1.properties()

