class IsFibonacciNumber:
    def solution(self,number):
        is_fibo_number=True
        p=0
        c=1
        n=p+c
        while(n<=number):
            n=p+c
            p=c
            c=n
            if n==number:
                is_fibo_number=True
            
        return is_fibo_number
                    
            

fibinstance=IsFibonacciNumber()
print(fibinstance.solution(0))