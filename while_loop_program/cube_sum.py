number=int(input("enter a number")) #
sum=0

while(number!=0):
    digit = number%10
    cube=digit**3
    sum=cube+sum
    number=number//10
print(sum)