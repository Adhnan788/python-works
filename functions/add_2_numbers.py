def add_numbers(num1,num2):
    result=(num1+num2)
    print(result)

add_numbers(5,6)

add_numbers(8,9)


#add number(100,200)

def number_chk(number):
    if number%2==0:
        return "even"
    else:
        return "odd"
print(number_chk(16))

print(number_chk(17))


# is_positive

def is_positive(number):
    if number>0:
        return True
    else:
        return False
print(is_positive(10))

def is_negative(number):
    if number<0:
        return True
    else:
        return False
print(is_negative(-13))


def max_two(num1,num2):
    if num1>num2:
        return num1
    else:
        return num2
print(max_two(1,3))
#



    