file_path="decision_making\\error_handling\\num.txt"

fr=open(file_path,"r",encoding="utf-8")
number=[]
for line in fr:
    line=line.rstrip("\n")

    try:
        num=int(line)
        number.append(num)
    except Exception as e:
        continue
print(number)
even=[even for even in number if even%2==0]
print(even)
count_even={e:even.count(e) for e in even }
print(count_even)