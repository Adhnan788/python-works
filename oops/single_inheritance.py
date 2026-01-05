class Person:
    name:str
    age:int
    gender:str

    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    def display(self):
        print(f"name: {self.name} age: {self.age} gender: {self.gender}")

class Student(Person):
    roll_number=int
    course=str

    def __init__(self, name, age, gender,roll_num,course):
        super().__init__(name, age, gender)
    
        self.roll_num=roll_num
        self.course= course

    def display(self):
        super().display()
        print(self.roll_num,self.course)

student_instance1=Student("hari",20,"male",1234,"django")
student_instance1.display()