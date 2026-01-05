class Car:
    name:str
    brand:str
    price:int
    color:str

    def set_car(self,name,brand,price,color):
        self.name=name
        self.brand=brand
        self.price=price
        

    def display(self):
        print("name",self.name)
        print("brand",self.brand)
        print("price",self.price)
        

car_instance1=Car()

car_instance1.set_car("17","bmw",1000000,"black")

car_instance1.display()