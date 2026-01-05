class Fibonacci:
    def solution(self,number):
        a=0
        b=1
        
        for i in range(number):
            print(a,end=" ")

            a,b=b,(a+b)

fib_instance=Fibonacci()
fib_instance.solution(10)


