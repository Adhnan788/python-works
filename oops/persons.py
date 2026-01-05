class Person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    @property
    def get_age(self):
        print(self.age)

    @property
    def get_gender(self):
        print(self.gender)

person_instance1=Person("Sai",26,"Male")
person_instance1.get_age
person_instance1.get_gender