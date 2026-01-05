def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1) #Q3
print(factorial(5))