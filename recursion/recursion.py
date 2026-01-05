"""
a function call itself is called recursion
"""
print("======")
def display_hello_world(limit):
    if limit==0:
        return 
    print("hello world")
    return display_hello_world(limit-1)
display_hello_world(5)
print("======")

def display_number(limit):
    if limit==1:
        return 1
    print(limit)
    return display_number(limit-1)
display_number(10)
print("======")

def display_numbers(limit):
    if limit==0:
        return
    print(limit)
    return display_numbers(limit-1)
display_numbers(15)

print("======")
def sum_of_numbers(limit):
    if limit==1:
        return 1
    return limit+sum_of_numbers(limit-1)
print(sum_of_numbers(5))
print("======")

"""
refer notebook
"""

def factorial(number):
    if number==0:
        return 1
    return number*factorial(number-1)
print(factorial(5))
print("======")

def digit_sum(number):
    if number==0:
        return 0
    return (number%10)+digit_sum(number//10)
print(digit_sum(321))
print("======")

def product_of_digit(number):
    if number==0:
        return 1
    return number%10*product_of_digit(number//10)
print(product_of_digit(123))
print("======")


def reverse_number(number):
    if number==0:
        return ""
    return str(number%10)+ str(reverse_number(number//10))
print(reverse_number(1234))
print("======")
