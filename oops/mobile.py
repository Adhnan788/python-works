class Mobile:
    title:str
    price:int
    brand:str
    features:str


    def __init__(self,title,price,brand,features):
        self.title=title
        self.price=price
        self.brand=brand
        self.features=features

    def display(self):
        print(f"title:{self.title} Brand:{self.brand} Price{self.price}")
        
mob_instance1=Mobile("iphone",59000,"apple","durable")
mob_instance1.display()
