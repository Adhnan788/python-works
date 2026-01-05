lst=["10","20","hello","300","hai","4 00"]
# error handling
# sum,min,max,sort

numbers=[]

for el in lst:
    try:
        num=int(el)

        numbers.append(num)
    except Exception as e:
        continue

print(numbers)

max_element= max(numbers)
min_element=min(numbers)
sort_element=sorted(numbers)
total=sum(numbers)

print("max",max_element)
print("min",min_element)
print("sort",sort_element)
print("total",total)
