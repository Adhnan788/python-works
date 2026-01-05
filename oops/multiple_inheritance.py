class Father:
    def father_skill(self):
        print("cricket skill")

class Mother:
    def mother_skill(self):
        print("cooking skill")


class Child(Father,Mother):
    pass

child_instance1=Child()
child_instance1.father_skill()
child_instance1.mother_skill()

