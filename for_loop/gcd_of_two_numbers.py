number1=int(input("enter number1 "))
number2=int(input("enter number2 "))

gcd=1

small_number=min(number1,number2)

for i in range(1,small_number+1):
    if number1%i==0 and number2%i==0:
        gcd=i
print(gcd)
