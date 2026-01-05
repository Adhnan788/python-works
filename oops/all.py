lst=[12,13,14,15,16,17,18]
# even_b_list= list(map(lambda n:n%2==0,lst))

even_b_list=[num%2==0 for num in lst]
is_all_even=all(even_b_list)
print(is_all_even)