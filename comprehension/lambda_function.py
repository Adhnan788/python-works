add_numbers=lambda n1,n2:n1+n2
print(add_numbers(4,5))

square=lambda n:n**2
print(square(5))

cube=lambda n:n**3
print(cube(5))

is_negative=lambda n:True if n<0 else False
print(is_negative(-5))

is_century_year=lambda year: True if year%100==0 else False
print(is_century_year(2010))