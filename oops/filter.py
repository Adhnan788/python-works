lst=[3,4,5,6,7,8,9,10]

even_numbers=list(filter(lambda n:n%2==0,lst))
print(even_numbers)

odd_numbers=list(filter(lambda n:n%2!=0,lst))
print(odd_numbers)
greater_5=list(filter(lambda n:n>5,lst))
print(greater_5)
