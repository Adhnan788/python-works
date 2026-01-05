arr=[1,5,7,9,12,15,16,19,20]
for i in arr:
    if i%2==0:
        print(i)


        for i in arr:
            if i%2!=0:
                print(i)
                
odd_count=0
for i in arr:
    if i%2!=0:
        odd_count+=1
        print(odd_count)


even_count=0
for i in arr:
    if i%2==0:
        even_count+=1
        print(even_count)
    



