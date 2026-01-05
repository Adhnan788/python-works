def factorial(number):
    if number<0:
        return
    fact=1                  #q2
    for i in range(1,number+1):
        fact=fact*i
    return fact
print(factorial(5))