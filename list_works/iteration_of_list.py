expenses=[1200,1300,1400,1500,1600,1500,1450]

#print("iteration using index")

#for i in range(0,len(expenses)):
#    print(expenses[i])
#print("object========")

#for e in expenses:
#    print(e)

#for e in expenses:
#    if e>1300:
#        print(e)

total=0
for e in expenses:
    total+=e
print(total)

avg=total/len(expenses)
print(avg)