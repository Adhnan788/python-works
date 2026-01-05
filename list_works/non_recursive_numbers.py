arr=[10,11,12,13,13,13,8,10,9]

non_recursive_numbers=[]

for num in arr:
    occ=arr.count(num)
    if occ==1:
        non_recursive_numbers.append(num)
print(non_recursive_numbers)
