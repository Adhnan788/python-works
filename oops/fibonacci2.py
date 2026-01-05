class Fibonacci:
    def solution(self,limit):
        p=0
        c=1
        print(c)
        print(p)

        for _ in range(1,limit-1):
            n=p+c
            print(n)
            p=c
            c=n

#call            
fib_instance=Fibonacci()
fib_instance.solution(5)