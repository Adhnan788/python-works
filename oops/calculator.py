class Calculator:
    def add(self,*args):
        print(sum(args))

add_instances=Calculator()
add_instances.add(100,200) 
