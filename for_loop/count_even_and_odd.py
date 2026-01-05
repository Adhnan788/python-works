number =int(input("enter number"))

even_count=0

odd_count=0

for i in range(1,number+1):

    if i%2==0:
        even_count+=1
    else:
        odd_count+=1
    
print("odd count=",odd_count)
print("even count=",even_count)